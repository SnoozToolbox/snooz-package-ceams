"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Checks of the annotation files, shared by "Validate Snooz Annotation File" (TSVValidatorMaster)
    and the "Input Files" step of the tools (PSGReaderSettingsView).

    - check_tsv_file: the checks of a Snooz .tsv annotation file made by the validator (encoding,
      header, columns, values, sleep stages).
    - read_annotation_facts: what Snooz knows about the annotations of a PSG file once it is added
      (annotation file, sleep stages), from the stages already read. No file is opened again.
    - annotation_issues: the problems and notes to show for these facts, with what to do.
"""
import os
import re

import pandas as pd

from CEAMSModules.PSGReader.commons import sleep_stages_name

# The columns of a Snooz .tsv annotation file
EXPECTED_COLUMNS = ['group', 'name', 'start_sec', 'duration_sec', 'channels']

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


def check_tsv_file(filename):
    """ The checks of "Validate Snooz Annotation File" for one Snooz .tsv annotation file.

        Returns a dict:
            utf8 : False if the file is not UTF-8 encoded (the other checks are then not made)
            format : the messages about the encoding, the header, the columns and the values
            stages : the messages about the sleep stages ("stage" group), checked only when the
                format is right
        The validator writes format + stages in its log. Both lists are empty for a valid file.
    """
    errors = []
    stage_errors = []

    # Check UTF-8 encoding
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            f.read()
    except UnicodeDecodeError:
        errors.append("File encoding is not UTF-8.")
        return {'utf8': False, 'format': errors, 'stages': stage_errors}

    # Manual TSV structure check
    expected_columns = EXPECTED_COLUMNS
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            header = lines[0].rstrip('\n').split('\t')
            expected_col_count = len(expected_columns)

            if header != expected_columns and header != expected_columns + ['time elapsed (HH:MM:SS)']:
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
            df = pd.read_csv(filename, sep='\t', encoding='utf-8', na_values=[''], keep_default_na=False)

            has_stage_group = False
            invalid_stage_names = set()
            uses_stage_4 = False

            # The loop over the rows is slow (about 0.5 s for 5,000 rows). When the whole columns show
            # that no row can give a message, the loop would only collect the sleep stages: they are
            # read from the columns instead. Otherwise the loop runs, with the same messages.
            if _rows_have_no_message(df):
                is_stage = df['group'].str.strip().str.lower() == 'stage'
                stage_names = df.loc[is_stage, 'name'].map(lambda name: str(name).strip())
                has_stage_group = bool(is_stage.any())
                uses_stage_4 = bool((stage_names == '4').any())
                invalid_stage_names = set(stage_names) - set(sleep_stages_name.values())
                rows = ()
            else:
                rows = df.iterrows()

            for idx, row in rows:
                for col in expected_columns:
                    val = row[col]
                    if pd.isna(val) or (isinstance(val, str) and val.strip() == ''):
                        errors.append(f"Row {idx}: Empty or missing value in column '{col}'")
                        continue

                if not pd.isna(row['group']) and not isinstance(row['group'], str):
                    errors.append(f"Row {idx}: 'group' should be str, got {type(row['group']).__name__}")
                if not pd.isna(row['name']) and not isinstance(row['name'], (str, int)):
                    errors.append(f"Row {idx}: 'name' should be int or str, got {type(row['name']).__name__}")
                if not pd.isna(row['start_sec']) and not isinstance(row['start_sec'], (float, int)):
                    errors.append(f"Row {idx}: 'start_sec' should be float or int, got {type(row['start_sec']).__name__}")
                if not pd.isna(row['duration_sec']) and not isinstance(row['duration_sec'], (float, int)):
                    errors.append(f"Row {idx}: 'duration_sec' should be float or int, got {type(row['duration_sec']).__name__}")
                if not pd.isna(row['channels']) and not isinstance(row['channels'], str):
                    errors.append(f"Row {idx}: 'channels' should be str, got {type(row['channels']).__name__}")

                # Sleep staging validation
                if row['group'].strip().lower() == 'stage':
                    has_stage_group = True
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

        except Exception as e:
            errors.append(f"File could not be read or processed: {str(e)}")

    return {'utf8': True, 'format': errors, 'stages': stage_errors}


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


def read_annotation_facts(filename, stages, duplicates_removed=0):
    """ What Snooz knows about the annotations of a PSG file, from the sleep stages already read.

        Parameters
            filename : the PSG file
            stages : the sleep stages given by the reader (DataFrame with a 'name' column). A file
                without sleep stages gives only stages "9" (or none).
            duplicates_removed : the sleep stages written twice, removed by the reader
        Returns a dict, saved with the file in the list of files.
    """
    names = set()
    if stages is not None and len(stages) > 0 and 'name' in stages.columns:
        names = set(str(name).strip() for name in stages['name'].unique())
    return {
        'edf': os.path.splitext(filename)[1].lower() == '.edf',
        'annotation_file': annotation_file_of(filename),
        # Same rule as the scoring status of the list of files ("scored" / "unscored")
        'stages_scored': len(names - {sleep_stages_name['undefined']}) > 0,
        'unknown_stages': sorted(names - set(sleep_stages_name.values())),
        'stage_4': sleep_stages_name['N4'] in names,
        'duplicates_removed': int(duplicates_removed or 0),
    }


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
                          "such as “Import Annotations from Text”."})
        else:
            issues.append({'level': NOTE, 'problem': "No annotation file next to the EDF file, so no event and no sleep stage.",
                'action': "Nothing to do for this tool. To use the events or the sleep stages of the recording, put its "
                          "Snooz .tsv annotation file in the same folder, with the same name as the EDF file."})
        return issues
    if sleep_stages_needed and not facts['stages_scored']:
        issues.append({'level': PROBLEM, 'problem': "No sleep stages.",
            'action': "Score the sleep stages with “Score Sleep Stages with YASA”, or import them with "
                      "“Import Sleep Stage Text Vector” or another import tool of “Preprocessing”."})
    if facts['unknown_stages']:
        names = ", ".join(facts['unknown_stages'][:6]) + (" ..." if len(facts['unknown_stages']) > 6 else "")
        issues.append({'level': PROBLEM if sleep_stages_needed else NOTE,
            'problem': f"Sleep stages with names that Snooz does not know ({names}).",
            'action': "Rename them with “Edit Annotations”. The Snooz names are 0 (W), 1 (N1), 2 (N2), 3 (N3), "
                      "5 (R) and 9 (not scored)."})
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


def _lines_not_numbers(annotation_file, columns, max_lines):
    """ The lines of an annotation file where a time column does not hold a number (line 1 = header). """
    try:
        df = pd.read_csv(annotation_file, sep='\t', encoding='utf-8', na_values=[''], keep_default_na=False)
    except Exception:
        return []
    lines = []
    for column in columns:
        if column not in df.columns:
            continue
        not_number = pd.to_numeric(df[column], errors='coerce').isna() & df[column].notna()
        for idx in df.index[not_number][:max_lines]:
            lines.append(f"Line {idx + 2}: '{column}' is not a number ({df.at[idx, column]!r})")
    return lines[:max_lines]


def tsv_format_issue(annotation_file, result, max_messages=3):
    """ The problem of an annotation file whose format is wrong (check_tsv_file), or None. """
    messages = result['format']
    if not messages:
        return None
    # A single bad line (a missing tab, a text in a time column) makes the whole column text, and the
    # validator then reports every row: the lines where the column is not a number are shown instead.
    type_columns = sorted(set(m.split("'")[1] for m in messages
                              if m.startswith("Row ") and "should be float or int" in m))
    if type_columns:
        lines = _lines_not_numbers(annotation_file, type_columns, max_messages)
        if lines:
            messages = [m for m in messages if not (m.startswith("Row ") and "should be float or int" in m)] + lines
    # The technical message that follows an empty value is left out when the value is reported
    if len(messages) > 1:
        messages = [m for m in messages if not m.startswith("File could not be read or processed:")] or messages
    # "Row 19" of the validator counts the rows of events from 0: the line in a text editor is 21
    messages = [re.sub(r"^Row (\d+):", lambda match: f"Line {int(match.group(1)) + 2}:", m) for m in messages]
    shown = messages[:max_messages]
    more = len(messages) - len(shown)
    details = " ".join(m if m.endswith('.') else m + '.' for m in shown) + (f" And {more} more." if more > 0 else "")
    return {'level': PROBLEM, 'problem': f"The annotation file is not in the Snooz format. {details}",
            'action': f"Correct {os.path.basename(annotation_file)}, or make it again with the import tool. "
                      "“Validate Snooz Annotation File” lists all the problems."}


def not_added_reason(filename):
    """ Why a PSG file could not be added: the format problem of its annotation file when there is one,
        otherwise "could not open file". """
    annotation_file = annotation_file_of(filename)
    if annotation_file is not None:
        issue = tsv_format_issue(annotation_file, check_tsv_file(annotation_file))
        if issue is not None:
            return issue['problem']
    return "could not open file"
