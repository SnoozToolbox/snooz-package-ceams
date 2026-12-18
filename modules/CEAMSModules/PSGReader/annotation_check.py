"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Checks of the annotation files, shared by "Validate Snooz Annotation File" (TSVValidatorMaster)
    and the "Input Files" step of the tools (PSGReaderSettingsView).

    - check_tsv_file: the checks of a Snooz .tsv annotation file made by the validator (encoding,
      header, columns, values, sleep stages).
    - read_annotation_facts: what Snooz knows about the annotations of a PSG file once it is added
      (annotation file, sleep stages from the stages already read, format of the annotation file).
    - reread_annotation_facts: the same facts read again at "Run" and for the report, with the changes
      made in the annotation file since the file was added.
    - annotation_issues: the problems and notes to show for these facts, with what to do.
"""
import os
import re

import pandas as pd

from CEAMSModules.PSGReader.commons import sleep_stages_group, sleep_stages_name

# The columns of a Snooz .tsv annotation file
EXPECTED_COLUMNS = ['group', 'name', 'start_sec', 'duration_sec', 'channels']
# The optional column of the time elapsed, written by Snooz (without the space before Snooz 1.1)
TIME_ELAPSED_COLUMNS = ['time elapsed (HH:MM:SS)', 'time elapsed(HH:MM:SS)']

# The pages of the documentation for the problems about fixing an annotation file: (text of the link, page
# under the address of the documentation). Shown as a link after "What to do" in the tables of the "Input
# Files" step (file_status), not in the tooltips.
DOC_ANNOTATION_FILE = ("the Snooz annotation file format", "user_guide/accepted_format.html#annotation-file-format")
DOC_SLEEP_STAGES = ("the sleep stages of Snooz", "user_guide/accepted_format.html#sleep-staging")

# Levels of an issue, and of the status of a file (its worst issue, "ok" without issue)
OK = 'ok'
NOTE = 'note'
PROBLEM = 'problem'


def _rows_have_no_message(df):
    """ True when the row loop of check_tsv_file would give no message for any row: all the columns,
        no empty value and the types the loop expects. False when unsure, so the loop then runs. """
    if any(column not in df.columns for column in EXPECTED_COLUMNS):
        return False
    rows = df[EXPECTED_COLUMNS]
    if rows.isna().any().any():
        return False
    for column in ('group', 'channels'):
        values = rows[column]
        if (values.dtype != object or not values.map(lambda value: isinstance(value, str)).all()
                or values.str.strip().eq('').any()):
            return False
    names = rows['name']
    if names.dtype == object:
        if not names.map(lambda value: isinstance(value, str) and value.strip() != '').all():
            return False
    elif not pd.api.types.is_integer_dtype(names):
        return False
    for column in ('start_sec', 'duration_sec'):
        values = rows[column]
        if pd.api.types.is_bool_dtype(values) or not (pd.api.types.is_float_dtype(values)
                                                       or pd.api.types.is_integer_dtype(values)):
            return False
    return True


def _rows_of_values(df):
    """ The rows of events as df.iterrows() gives them (index, value of each column), from a list of the
        values of each column: the same Python values, without a pandas Series per row (about 50 times
        faster, a few hundredths of a second for 5,000 events). """
    if not any(dtype == object for dtype in df.dtypes):
        # Without a column of text, iterrows gives the values in one common type: kept as it is
        return df.iterrows()
    values = [df[column].tolist() for column in EXPECTED_COLUMNS]
    return ((idx, dict(zip(EXPECTED_COLUMNS, row))) for idx, row in zip(df.index, zip(*values)))


def _data_line_numbers(lines, n_rows):
    """ The line in the file (line 1 = header) of each row of events read by pandas, which skips the empty
        lines and the lines of spaces. None when the rows and the lines do not match (a text in quotes
        over several lines). """
    numbers = [number for number, line in enumerate(lines[1:], start=2) if line.strip(' \r\n') != '']
    return numbers if len(numbers) == n_rows else None


def check_tsv_file(filename):
    """ The checks of "Validate Snooz Annotation File" for one Snooz .tsv annotation file.

        Returns a dict:
            utf8 : False if the file is not UTF-8 encoded (the other checks are then not made)
            format : the messages about the encoding, the header, the columns and the values
            stages : the messages about the sleep stages ("stage" group), checked only when the
                format is right
            stage_groups : the groups named "stage" in any case or with spaces, such as "Stage"
        The validator writes format + stages in its log. Both lists are empty for a valid file.
        The messages give the line in the file, as a text editor or a spreadsheet numbers it (line 1 =
        header). A UTF-8 file that starts with a byte order mark (BOM) is read as the EDF reader does.
    """
    errors = []
    stage_errors = []
    stage_groups = []

    # Check UTF-8 encoding
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            f.read()
    except UnicodeDecodeError:
        errors.append("File encoding is not UTF-8.")
        return {'utf8': False, 'format': errors, 'stages': stage_errors, 'stage_groups': stage_groups}

    # Manual TSV structure check
    expected_columns = EXPECTED_COLUMNS
    lines = []
    try:
        with open(filename, 'r', encoding='utf-8-sig') as f:
            lines = f.readlines()
            if not lines:
                errors.append("File is empty. Expected a header line and one line per event.")
                return {'utf8': True, 'format': errors, 'stages': stage_errors, 'stage_groups': stage_groups}
            header = lines[0].rstrip('\n').split('\t')
            expected_col_count = len(expected_columns)

            if header != expected_columns and header not in [expected_columns + [column] for column in TIME_ELAPSED_COLUMNS]:
                errors.append(f"Header mismatch. Expected {expected_columns}, but got {header}")

            for i, line in enumerate(lines[1:], start=2):  # start=2 for line numbers
                if line.strip():  # skip blank lines
                    fields = line.rstrip('\n').split('\t')
                    if len(fields) != expected_col_count and len(fields) != expected_col_count + 1:
                        errors.append(f"Line {i}: Expected {expected_col_count} columns, but found {len(fields)} → Possible missing value or tab")

    except Exception as e:
        errors.append(f"File could not be read during line check: {str(e)}")

    # Only continue if structure is valid
    if not errors:
        try:
            df = pd.read_csv(filename, sep='\t', encoding='utf-8-sig', na_values=[''], keep_default_na=False)
            # The line in the file of each row (the rows count the events from 0)
            line_numbers = _data_line_numbers(lines, len(df))

            def line_of(idx):
                return line_numbers[idx] if line_numbers is not None else idx + 2

            has_stage_group = False
            invalid_stage_names = set()
            uses_stage_4 = False

            # When the whole columns show that no row can give a message, the loop would only collect the
            # sleep stages: they are read from the columns instead. Otherwise the loop runs, with the same
            # messages, over the values of the rows (_rows_of_values, faster than df.iterrows()).
            if _rows_have_no_message(df):
                is_stage = df['group'].str.strip().str.lower() == 'stage'
                stage_names = df.loc[is_stage, 'name'].map(lambda name: str(name).strip())
                has_stage_group = bool(is_stage.any())
                uses_stage_4 = bool((stage_names == '4').any())
                invalid_stage_names = set(stage_names) - set(sleep_stages_name.values())
                rows = ()
            else:
                rows = _rows_of_values(df)

            for idx, row in rows:
                for col in expected_columns:
                    val = row[col]
                    if pd.isna(val) or (isinstance(val, str) and val.strip() == ''):
                        errors.append(f"Line {line_of(idx)}: Empty or missing value in column '{col}'")
                        continue

                if not pd.isna(row['group']) and not isinstance(row['group'], str):
                    errors.append(f"Line {line_of(idx)}: 'group' should be str, got {type(row['group']).__name__}")
                if not pd.isna(row['name']) and not isinstance(row['name'], (str, int)):
                    errors.append(f"Line {line_of(idx)}: 'name' should be int or str, got {type(row['name']).__name__}")
                if not pd.isna(row['start_sec']) and not isinstance(row['start_sec'], (float, int)):
                    errors.append(f"Line {line_of(idx)}: 'start_sec' should be float or int, got {type(row['start_sec']).__name__}")
                if not pd.isna(row['duration_sec']) and not isinstance(row['duration_sec'], (float, int)):
                    errors.append(f"Line {line_of(idx)}: 'duration_sec' should be float or int, got {type(row['duration_sec']).__name__}")
                if not pd.isna(row['channels']) and not isinstance(row['channels'], str):
                    errors.append(f"Line {line_of(idx)}: 'channels' should be str, got {type(row['channels']).__name__}")

                # Sleep staging validation. A row without a group, or without a name, is reported above and the
                # check goes on to the next rows (it stopped at the first row without a group).
                if isinstance(row['group'], str) and row['group'].strip().lower() == 'stage':
                    has_stage_group = True
                    if pd.isna(row['name']):
                        continue
                    stage_name = str(row['name']).strip()

                    if stage_name == '4' or stage_name == 4:
                        uses_stage_4 = True

                    if stage_name not in sleep_stages_name.values():
                        invalid_stage_names.add(stage_name)

            if not has_stage_group:
                stage_errors.append("No 'stage' group found — this recording may lack sleep staging annotations.")

            if invalid_stage_names:
                stage_errors.append(f"Invalid stage values found (not in {list(sleep_stages_name.values())}): {sorted(invalid_stage_names)}")

            if uses_stage_4:
                stage_errors.append("Detected stage value = 4. Please consider renaming stages using the preprocessing tool → Edit Annotations.")

            # Snooz reads the sleep stages only in the group "stage", written exactly so
            stage_groups = sorted(set(group for group in df['group'].dropna().unique()
                                      if isinstance(group, str) and group.strip().lower() == sleep_stages_group))
            if stage_groups and sleep_stages_group not in stage_groups:
                stage_errors.append(f"Sleep stages in the group {stage_groups[0]!r}. Snooz reads the sleep stages only in the "
                                    f"group '{sleep_stages_group}' (lowercase, without spaces). Rename the group with Edit Annotations.")

        except Exception as e:
            # A double quote at the start of a value opens a text up to the next double quote: pandas counts
            # the rows from the header (row 0), so row N is line N + 1
            quote = re.search(r"EOF inside string starting at row (\d+)", str(e))
            if quote:
                errors.append(f"Line {int(quote.group(1)) + 1}: A double quote (\") starts a text that is never closed, "
                              "so the lines after it cannot be read")
            else:
                errors.append(f"File could not be read or processed: {str(e)}")

    return {'utf8': True, 'format': errors, 'stages': stage_errors, 'stage_groups': stage_groups}


def annotation_file_of(filename):
    """ The annotation file of a PSG file, or None.

        For an EDF file, the .tsv file with the same name in the same folder (or the .txt file, also
        read by the EDF reader). The other formats keep their annotations in the recording: None.
    """
    basename, extension = os.path.splitext(filename)
    if extension.lower() != '.edf':
        return None
    for annotation_extension in ('.tsv', '.txt'):
        if os.path.isfile(basename + annotation_extension):
            return basename + annotation_extension
    return None


def read_tsv_sleep_stages(annotation_file):
    """ The sleep stages of a Snooz .tsv annotation file as the EDF reader gives them, without opening the
        EDF file: the events of the group "stage", the name before "@@", and the stages written twice
        (same start and duration) removed, the last one kept (PSGReaderManager.get_sleep_stages).
        The file is read as the EDF reader reads it (LunaFile.open_file), except the channels.
        Returns (stages, number of stages removed), or (None, 0) when the EDF reader could not read it. """
    try:
        with open(annotation_file, 'r', encoding='utf_8') as f:
            header_columns = f.readline().strip().split('\t')
        if "time elapsed(HH:MM:SS)" in header_columns:
            names = [column for column in header_columns if column in EXPECTED_COLUMNS]
        else:
            names = EXPECTED_COLUMNS
        events = pd.read_csv(annotation_file, header=0, encoding='utf_8', names=names, sep='\t',
                             usecols=range(len(EXPECTED_COLUMNS)), converters={0: str, 1: str, 2: float, 3: float})
        stages = events[events['group'] == sleep_stages_group].copy()
        stages['name'] = [name.split("@@")[0] if isinstance(name, str) and '@@' in name else name
                          for name in stages['name'].tolist()]
        before = len(stages)
        stages = stages.drop_duplicates(subset=['start_sec', 'duration_sec'], keep='last')
        return stages, before - len(stages)
    except Exception:
        return None, 0


def reread_annotation_facts(filename, facts):
    """ The facts of a PSG file read again, with the changes made in its annotation file since the file
        was added ("Run" and "Annotation validation report"). For an EDF file, the annotation file is
        looked for again and its sleep stages are read from it as the EDF reader reads them. The other
        formats keep their annotations in the recording, their facts are kept. Returns the facts. """
    if facts is None or not facts['edf']:
        return facts
    annotation_file = annotation_file_of(filename)
    stages, duplicates_removed = None, 0
    if annotation_file is not None:
        stages, duplicates_removed = read_tsv_sleep_stages(annotation_file)
        if stages is None:
            # The EDF reader cannot read the file either: its sleep stages are left as they were, and the
            # format check says what is wrong
            facts['annotation_file'] = annotation_file
            return check_annotation_file(facts)
    return read_annotation_facts(filename, stages, duplicates_removed)


def read_annotation_facts(filename, stages, duplicates_removed=0, check_format=True):
    """ What Snooz knows about the annotations of a PSG file: the sleep stages already read, and the
        format of its annotation file, checked as "Validate Snooz Annotation File" does (the file is
        read once more, a few hundredths of a second for a valid file).

        Parameters
            filename : the PSG file
            stages : the sleep stages given by the reader (DataFrame with a 'name' column). A file
                without sleep stages gives only stages "9" (or none).
            duplicates_removed : the sleep stages written twice, removed by the reader
            check_format : False to leave out the format of the annotation file
        Returns a dict, saved with the file in the list of files.
    """
    names = set()
    if stages is not None and len(stages) > 0 and 'name' in stages.columns:
        names = set(str(name).strip() for name in stages['name'].unique())
    facts = {
        'edf': os.path.splitext(filename)[1].lower() == '.edf',
        'annotation_file': annotation_file_of(filename),
        # Same rule as the scoring status of the list of files ("scored" / "unscored")
        'stages_scored': len(names - {sleep_stages_name['undefined']}) > 0,
        # A stage without a name is a problem of the format of the file, given with its line
        'unknown_stages': sorted(names - set(sleep_stages_name.values()) - {''}),
        'stage_4': sleep_stages_name['N4'] in names,
        'duplicates_removed': int(duplicates_removed or 0),
        'format_issue': None,
        'other_stage_groups': [],
    }
    if check_format:
        check_annotation_file(facts)
    return facts


def check_annotation_file(facts):
    """ Read the annotation file of a PSG file (its facts) as "Validate Snooz Annotation File" does, and
        keep in the facts its format problem (format_issue) and the groups of sleep stages that Snooz does
        not read, such as "Stage" (other_stage_groups). Returns the facts. """
    facts['format_issue'], stage_groups = None, []
    if facts.get('annotation_file'):
        result = check_tsv_file(facts['annotation_file'])
        facts['format_issue'] = tsv_format_issue(facts['annotation_file'], result)
        stage_groups = result.get('stage_groups', [])
    facts['other_stage_groups'] = [group for group in stage_groups if group != sleep_stages_group]
    return facts


def annotation_issues(facts, sleep_stages_needed=True, annotation_file_needed=None):
    """ The problems and notes of a file, each a dict with level, problem and action (what to do).

        sleep_stages_needed : False for the tools that make the sleep stages or do not use them
            (option "sleep_stages_needed" of the PSGReader module in the tool).
        annotation_file_needed : True when the tool needs the annotation file of an EDF file even
            without sleep stages (the slow waves of "Visualize Slow Waves"). By default, the same as
            sleep_stages_needed.
    """
    issues = []
    if facts is None:
        return issues
    if annotation_file_needed is None:
        annotation_file_needed = sleep_stages_needed
    if facts['edf'] and facts['annotation_file'] is None:
        if annotation_file_needed:
            issues.append({'level': PROBLEM, 'problem': "No annotation file next to the EDF file.",
                'action': "Put the Snooz .tsv annotation file in the same folder, with the same name as the EDF file. "
                          "For annotations in another format, make it first with an import tool of “Preprocessing”, "
                          "such as “Import Annotations from Text”.", 'doc': DOC_ANNOTATION_FILE})
        else:
            issues.append({'level': NOTE, 'problem': "No annotation file next to the EDF file, so no event and no sleep stage.",
                'action': "Nothing to do for this tool. To use the events or the sleep stages of the recording, put its "
                          "Snooz .tsv annotation file in the same folder, with the same name as the EDF file."})
        return issues
    if sleep_stages_needed and not facts['stages_scored'] and facts.get('other_stage_groups'):
        groups = ", ".join(f"“{group}”" for group in facts['other_stage_groups'])
        issues.append({'level': PROBLEM, 'problem': f"No sleep stages in the group “{sleep_stages_group}”. The file has the "
                                                    f"group {groups}, and Snooz reads the sleep stages only in “{sleep_stages_group}”, "
                                                    "in lowercase and without spaces.",
            'action': f"Rename the group to “{sleep_stages_group}” with “Edit Annotations”.", 'doc': DOC_SLEEP_STAGES})
    elif sleep_stages_needed and not facts['stages_scored']:
        issues.append({'level': PROBLEM, 'problem': "No sleep stages.",
            'action': "Score the sleep stages with “Score Sleep Stages with YASA”, or import them with "
                      "“Import Sleep Stage Text Vector” or another import tool of “Preprocessing”.", 'doc': DOC_SLEEP_STAGES})
    if facts['unknown_stages']:
        names = ", ".join(facts['unknown_stages'][:6]) + (" ..." if len(facts['unknown_stages']) > 6 else "")
        issue: dict = {'level': PROBLEM if sleep_stages_needed else NOTE,
            'problem': f"Sleep stages with names that Snooz does not know ({names}).",
            'action': "Rename them with “Edit Annotations”. The Snooz names are 0 (W), 1 (N1), 2 (N2), 3 (N3), "
                      "5 (R) and 9 (not scored)."}
        if sleep_stages_needed:
            issue['doc'] = DOC_SLEEP_STAGES
        issues.append(issue)
    if sleep_stages_needed and facts['stage_4']:
        issues.append({'level': NOTE, 'problem': "Stage 4 (N4).",
            'action': "Converted to N3 during the run, nothing to do."})
    if sleep_stages_needed and facts['duplicates_removed'] > 0:
        issues.append({'level': NOTE, 'problem': f"Sleep stages written twice ({facts['duplicates_removed']}).",
            'action': "The duplicates are removed during the run (the last one is kept), nothing to do."})
    return issues


def status_level(issues):
    """ The status of a file: its worst issue, OK without issue. """
    levels = [issue['level'] for issue in issues]
    if PROBLEM in levels:
        return PROBLEM
    if NOTE in levels:
        return NOTE
    return OK


def _lines_not_numbers(annotation_file, columns):
    """ The lines of an annotation file where a time column does not hold a number (line 1 = header),
        in the order of the file. """
    try:
        with open(annotation_file, 'r', encoding='utf-8-sig') as f:
            file_lines = f.readlines()
        df = pd.read_csv(annotation_file, sep='\t', encoding='utf-8-sig', na_values=[''], keep_default_na=False)
    except Exception:
        return []
    line_numbers = _data_line_numbers(file_lines, len(df))
    found = []
    for column in columns:
        if column not in df.columns:
            continue
        not_number = pd.to_numeric(df[column], errors='coerce').isna() & df[column].notna()
        for idx in df.index[not_number]:
            line = line_numbers[idx] if line_numbers is not None else idx + 2
            value = df.at[idx, column]
            # A decimal comma (French settings of a spreadsheet or a script)
            comma = ", a comma instead of a dot" if isinstance(value, str) and _is_number(value.replace(',', '.')) else ""
            found.append((line, EXPECTED_COLUMNS.index(column), f"Line {line}: '{column}' is not a number ({value!r}{comma})"))
    return [message for _, _, message in sorted(found)]


def _is_number(text):
    try:
        float(text)
        return True
    except ValueError:
        return False


# A message of the validator about a time column that is not a number, given for every row of the column
_TYPE_MESSAGE = re.compile(r"^Line \d+: '[^']+' should be float or int")


def tsv_format_issue(annotation_file, result, max_messages=3):
    """ The problem of an annotation file whose format is wrong (check_tsv_file), or None. """
    messages = result['format']
    if not messages:
        return None
    # A single bad line (a missing tab, a text in a time column) makes the whole column text, and the
    # validator then reports every row: the lines where the column is not a number are shown instead.
    type_columns = sorted(set(m.split("'")[1] for m in messages if _TYPE_MESSAGE.match(m)))
    if type_columns:
        lines = _lines_not_numbers(annotation_file, type_columns)
        if lines:
            messages = [m for m in messages if not _TYPE_MESSAGE.match(m)] + lines
    # The technical message that follows an empty value is left out when the value is reported
    if len(messages) > 1:
        messages = [m for m in messages if not m.startswith("File could not be read or processed:")] or messages
    shown = messages[:max_messages]
    more = len(messages) - len(shown)
    details = " ".join(m if m.endswith('.') else m + '.' for m in shown) + (f" And {more} more." if more > 0 else "")
    return {'level': PROBLEM, 'problem': f"The annotation file is not in the Snooz format. {details}",
            'action': f"Correct {os.path.basename(annotation_file)}, or make it again with the import tool. "
                      "“Validate Snooz Annotation File” lists all the problems.", 'doc': DOC_ANNOTATION_FILE}


def annotation_format_issue(annotation_file):
    """ The format problem of an annotation file (checks of "Validate Snooz Annotation File"), or None. """
    return tsv_format_issue(annotation_file, check_tsv_file(annotation_file))


def not_added_reason(filename):
    """ Why a PSG file could not be added: the format problem of its annotation file when there is one,
        otherwise "could not open file". """
    annotation_file = annotation_file_of(filename)
    if annotation_file is not None:
        issue = annotation_format_issue(annotation_file)
        if issue is not None:
            return issue['problem']
        if _has_no_event(annotation_file):
            # The EDF reader cannot open an annotation file without events
            return (f"The annotation file has its header but no event, and Snooz cannot open the recording with it. "
                    f"Delete {os.path.basename(annotation_file)} (it holds no annotation) to open the recording "
                    "without annotations.")
    return "could not open file"


def unreadable_annotation_action(filename):
    """ What to do when the EDF reader cannot open a recording whose .edf file is readable: the problem is
        then its annotation file. For the error of PSGReader and PSGWriter at "Run" (the hint of the error).
    """
    annotation_file = annotation_file_of(filename)
    if annotation_file is None:
        return None
    issue = annotation_format_issue(annotation_file)
    if issue is not None:
        return issue['action']
    name = os.path.basename(annotation_file)
    if _has_no_event(annotation_file):
        return f"{name} has its header but no event. Delete it to open the recording without annotations."
    return (f"Check {name} with “Validate Snooz Annotation File” (Preprocessing). If it shows no problem, use "
            "“Report this problem” in the log window (“Help > Logs”) to send us the log.")


def _has_no_event(annotation_file):
    """ True when the annotation file has its header line and no line of event. """
    try:
        with open(annotation_file, 'r', encoding='utf-8-sig') as f:
            return all(line.strip() == '' for line in f.readlines()[1:])
    except (OSError, UnicodeDecodeError):
        return False
