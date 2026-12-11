"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Status of the annotations of each file in the list of the "Input Files" step.
    A round mark drawn by the code in the colors of the theme, a check when there is nothing to
    report, an exclamation mark for a note and a cross for a problem. The tooltip of the file
    gives its path, what was found and, for each problem or note, what to do.
"""
import os
from contextlib import contextmanager

from qtpy import QtCore, QtGui, QtWidgets
from qtpy.QtCore import Qt

from CEAMSModules.PSGReader.annotation_check import NOTE, OK, PROBLEM, annotation_issues, status_level

# Qt.UserRole, or its value (256) when Qt is a stub: the module is also loaded in the headless runs, through
# PSGReader/__init__.py, where the stub of Qt has no UserRole
_USER_ROLE = getattr(Qt, 'UserRole', 0x0100)
# The data of a file item that keeps the facts of its annotations (read_annotation_facts)
FACTS_ROLE = _USER_ROLE + 3
# The data of a file item that keeps its status (OK, NOTE or PROBLEM), counted in the line under the list
LEVEL_ROLE = _USER_ROLE + 4

# The address of the documentation, when Snooz does not give it (config.DOCUMENTATION_URL)
_DOCUMENTATION_URL = "https://snooz-toolbox-documentation.readthedocs.io/latest/"

# Colors of the "success", "warning" and "danger" tokens of the Snooz themes (light, dark)
_COLORS = {OK: ('#16a34a', '#34c26b'), NOTE: ('#d97706', '#f0a030'), PROBLEM: ('#dc2626', '#ef5350')}
# Size of the mark (pixels), drawn 3 times larger to stay sharp on high resolution screens
_SIZE = 16
_SCALE = 3
_icons = {}
_icon_uris = {}


def _dark_theme():
    app = QtWidgets.QApplication.instance()
    return app is not None and app.palette().color(QtGui.QPalette.Window).lightness() < 128


def status_icon(level):
    """ The mark of a status (OK, NOTE or PROBLEM), as an icon for the list of files. """
    dark = _dark_theme()
    key = (level, dark)
    if key not in _icons:
        pixmap = QtGui.QPixmap(_SIZE * _SCALE, _SIZE * _SCALE)
        pixmap.fill(Qt.transparent)
        painter = QtGui.QPainter(pixmap)
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        painter.scale(_SCALE, _SCALE)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QtGui.QColor(_COLORS[level][1 if dark else 0]))
        painter.drawEllipse(QtCore.QRectF(2, 2, 12, 12))
        painter.setPen(QtGui.QPen(QtGui.QColor('#ffffff'), 1.6, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        painter.setBrush(Qt.NoBrush)
        if level == OK:
            painter.drawPolyline(QtGui.QPolygonF([QtCore.QPointF(5.2, 8.2), QtCore.QPointF(7.2, 10.2), QtCore.QPointF(10.8, 6.0)]))
        elif level == NOTE:
            painter.drawLine(QtCore.QPointF(8, 5), QtCore.QPointF(8, 8.6))
            painter.drawPoint(QtCore.QPointF(8, 11))
        else:
            painter.drawLine(QtCore.QPointF(5.8, 5.8), QtCore.QPointF(10.2, 10.2))
            painter.drawLine(QtCore.QPointF(10.2, 5.8), QtCore.QPointF(5.8, 10.2))
        painter.end()
        pixmap.setDevicePixelRatio(_SCALE)
        _icons[key] = QtGui.QIcon(pixmap)
    return _icons[key]


def file_issues(facts, sleep_stages_needed=True, annotation_file_needed=None):
    """ The problems and notes of a file: the format of its annotation file first, then those of its
        annotations. """
    issues = annotation_issues(facts, sleep_stages_needed, annotation_file_needed)
    if facts and facts.get('format_issue'):
        issues.insert(0, facts['format_issue'])
    return issues


def status_tooltip(filename, facts, issues):
    """ The tooltip of a file: its path, what was found, and each problem or note with what to do. """
    if facts['edf']:
        found = (f"Annotation file {os.path.basename(facts['annotation_file'])}."
                 if facts['annotation_file'] else "No annotation file.")
    else:
        found = "Events read from the recording."
    found += " Sleep stages found." if facts['stages_scored'] else " No sleep stages."
    lines = [filename, found]
    if issues:
        lines.append("")
        lines += [f"• {issue['problem']} {issue['action']}" for issue in issues]
    else:
        lines.append("The annotations look valid.")
    return "\n".join(lines)


def apply_status(item, facts, sleep_stages_needed=True, annotation_file_needed=None):
    """ Keep the facts on the file item, show its mark and its tooltip. Returns its issues. """
    item.setData(facts, FACTS_ROLE)
    issues = file_issues(facts, sleep_stages_needed, annotation_file_needed)
    item.setData(status_level(issues), LEVEL_ROLE)
    item.setIcon(status_icon(status_level(issues)))
    item.setToolTip(status_tooltip(item.data(Qt.UserRole + 1), facts, issues))
    return issues


def status_icon_html(level):
    """ The mark of a status in a rich text (the same picture as in the list of files). """
    key = (level, _dark_theme())
    if key not in _icon_uris:
        buffer = QtCore.QBuffer()
        buffer.open(QtCore.QIODevice.WriteOnly)
        status_icon(level).pixmap(_SIZE * _SCALE, _SIZE * _SCALE).save(buffer, 'PNG')
        _icon_uris[key] = 'data:image/png;base64,' + bytes(buffer.data().toBase64()).decode()
    # A little larger than in the list, where the text of the callout is smaller
    size = round(_SIZE * 1.25)
    return f'<img src="{_icon_uris[key]}" width="{size}" height="{size}" style="vertical-align: middle">'


def annotation_summary(files_model, sleep_stages_checked=True):
    """ The callout under the list of files: the marks of the list with their number of files, and where to
        see the details. Returns (rich text, variant of the callout, tooltip), or ("", "", "") without files.
        sleep_stages_checked : False in the tools that do not need the sleep stages. """
    levels = [files_model.item(row, 0).data(LEVEL_ROLE) for row in range(files_model.rowCount())]
    if not levels:
        return "", "", ""
    n_valid, n_notes, n_problems = levels.count(OK), levels.count(NOTE), levels.count(PROBLEM)
    if n_notes == 0 and n_problems == 0:
        files = f"the {n_valid} files" if n_valid > 1 else "the file"
        marks = f"<br/>{status_icon_html(OK)}&nbsp;The annotations of {files} look valid."
    else:
        # One row of cells that do not wrap: Qt breaks a line after a picture even in a span that does not
        # wrap, which separated a mark from its number in a narrow list
        counts = [(OK, n_valid, "valid", "valid"), (NOTE, n_notes, "note", "notes"),
                  (PROBLEM, n_problems, "problem", "problems")]
        cells = "".join(f'<td style="white-space: nowrap">{status_icon_html(level)}&nbsp;{n}&nbsp;'
                        f'{one if n == 1 else many}&nbsp;&nbsp;&nbsp;</td>' for level, n, one, many in counts if n > 0)
        marks = f'<table cellspacing="0" cellpadding="0"><tr>{cells}</tr></table>Point at a file for details.'
    checked = "the annotation file and the sleep stages" if sleep_stages_checked else "the annotation file"
    tooltip = (f"The marks in the list check {checked} of each PSG file. A green mark means valid, an amber "
               "mark a note, and a red mark a problem to fix. Point at a file for what was found and what to "
               "do, or open “Annotation validation report” for the whole list.")
    # The table of the marks starts on its own line, without a line break after the title
    return f"<b>Annotation check</b>{marks}", ("warning" if n_problems else "info"), tooltip


def follow_annotation_summary(frame, label, files_model, sleep_stages_checked=lambda: True):
    """ Keep the callout under the list of files up to date when files are added, removed or checked. It is
        hidden without files, blue (info) without problem and amber (warning) with a problem.
        The update waits until the list has not changed for 100 ms, so adding many files updates it once: the
        progress window of "Add files" handles the events after each file, and an update at once redid the
        callout and the layout of the step for each file (1.7 s for 200 files).
        sleep_stages_checked : a function, since a tool can change it (scored or unscored detection). """
    timer = QtCore.QTimer(label)
    timer.setSingleShot(True)
    timer.setInterval(100)

    def update():
        text, variant, tooltip = annotation_summary(files_model, sleep_stages_checked())
        label.setText(text)
        frame.setToolTip(tooltip)
        if variant and frame.property("variant") != variant:
            frame.setProperty("variant", variant)
            # The style sheet colors the callout from its variant: read again when it changes
            frame.style().unpolish(frame)
            frame.style().polish(frame)
        frame.setVisible(bool(text))

    timer.timeout.connect(update)
    for signal in (files_model.rowsInserted, files_model.rowsRemoved, files_model.modelReset, files_model.dataChanged,
                   files_model.layoutChanged):
        signal.connect(lambda *args: timer.start())
    update()
    return timer


@contextmanager
def _many_item_changes(files_model):
    """ The data of all the file items changes (facts, mark, tooltip): the model tells it once at the end.
        Each change sent itemChanged, which the step connects to its file selection (montages and channels
        filtered again), about five times per file: 33 s for 200 files at "Run" instead of a few seconds.
        The end is told as a change of layout: a dataChanged would send itemChanged again for each file. """
    blocked = files_model.blockSignals(True)
    try:
        yield
    finally:
        files_model.blockSignals(blocked)
        # The list and the callout under it follow (follow_annotation_summary)
        files_model.layoutAboutToBeChanged.emit()
        files_model.layoutChanged.emit()


def update_marks(files_model, sleep_stages_needed=True, annotation_file_needed=None):
    """ The marks and tooltips of all the files again from their facts, when the need of the sleep stages
        changes (scored or unscored detection of "Detect REM events with YASA"). """
    with _many_item_changes(files_model):
        for row in range(files_model.rowCount()):
            item = files_model.item(row, 0)
            facts = item.data(FACTS_ROLE)
            if facts is not None:
                apply_status(item, facts, sleep_stages_needed, annotation_file_needed)


def _what_to_do(issue):
    """ What to do for an issue in the tables of the step (report, window at "Run"). For a problem about
        fixing the annotation file, a link to the page of the documentation follows it, when the table
        window of Snooz shows links (TableDialog.shows_links). The tooltips keep the text only. """
    doc = issue.get('doc')
    if doc is None:
        return issue['action']
    # Imported here: the widgets of Snooz are needed only for the tables
    import html
    import config
    from widgets.TableDialog import TableDialog
    if not getattr(TableDialog, 'shows_links', False):
        return issue['action']
    text, page = doc
    address = getattr(config, 'DOCUMENTATION_URL', _DOCUMENTATION_URL) + page
    return f'{html.escape(issue["action"], quote=False)} See <a href="{address}">{text}</a> in the documentation.'


def reread_annotation_files(parent, files_model, sleep_stages_needed=True, annotation_file_needed=None):
    """ Read the annotation files of the list again (reread_annotation_facts), so the facts, the marks and
        the scoring status of each file follow the changes made since the files were added.
        Returns the rows of the problems and notes (File, Kind, Problem, What to do) and the files with
        a problem. """
    from CEAMSModules.PSGReader.annotation_check import reread_annotation_facts

    n_files = files_model.rowCount()
    progress = QtWidgets.QProgressDialog("Reading the annotation files...", None, 0, n_files, parent)
    progress.setWindowModality(Qt.ApplicationModal)
    progress.setMinimumDuration(0)
    progress.show()
    rows = []
    files_with_problems = set()
    with _many_item_changes(files_model):
        for row in range(n_files):
            progress.setValue(row)
            item = files_model.item(row, 0)
            filename = item.data(Qt.UserRole + 1)
            facts = item.data(FACTS_ROLE)
            if facts is None:
                continue
            facts = reread_annotation_facts(filename, facts)
            # The scoring status of the file (PSGReaderSettingsView.is_stages_scored)
            item.setData('scored' if facts['stages_scored'] else 'unscored', Qt.UserRole + 2)
            issues = apply_status(item, facts, sleep_stages_needed, annotation_file_needed)
            if status_level(issues) == PROBLEM:
                files_with_problems.add(filename)
            for issue in issues:
                rows.append({"File": os.path.basename(filename),
                             "Kind": "Problem" if issue['level'] == PROBLEM else "Note",
                             "Problem": issue['problem'],
                             "What to do": _what_to_do(issue)})
    progress.setValue(n_files)
    progress.close()
    return rows, files_with_problems


def check_annotation_files(parent, files_model, sleep_stages_needed=True, annotation_file_needed=None):
    """ "Annotation validation report" of the "Input Files" step: the problems and notes of each file in a table,
        with what to do. The annotation files are read again, so the marks and the table follow the
        changes made in the files since they were added. """
    # Imported here: the widgets of Snooz are needed only when the button is clicked
    import pandas as pd
    from widgets.TableDialog import TableDialog
    from widgets.WarningDialog import WarningDialog

    n_files = files_model.rowCount()
    if n_files == 0:
        WarningDialog("Add files before checking their annotation files.")
        return
    rows, files_with_problems = reread_annotation_files(parent, files_model, sleep_stages_needed, annotation_file_needed)
    if len(rows) == 0:
        QtWidgets.QMessageBox.information(parent, "Annotation validation report",
            f"The annotations look valid for the {n_files} files." if n_files > 1 else "The annotations look valid.")
        return
    message = _count_text(len(files_with_problems), n_files) + " The tooltip of each file in the list gives its problems too."
    table = TableDialog(df=pd.DataFrame(rows, columns=["File", "Kind", "Problem", "What to do"]),
                        title="Annotation validation report", message=message, showDownloadButton=True)
    table.exec_()


def _count_text(n_problems, n_files):
    """ How many files have a problem, for the report and the window at "Run". """
    if n_problems == 0:
        return f"No problem in the {n_files} files, only notes." if n_files > 1 else "No problem, only notes."
    if n_files == 1:
        return "The file has a problem."
    return f"{n_problems} of the {n_files} files {'has' if n_problems == 1 else 'have'} a problem."


def read_problems_for_run(parent, files_model, sleep_stages_needed=True, annotation_file_needed=None):
    """ The annotation files read again at "Run" (reread_annotation_files), so the changes made since the
        files were added are included and the marks follow. Returns the problems only, the issues that
        may stop a file with an error during the run (File, Problem, What to do). The notes are left out:
        they do not stop the run, and they stay in the list and in the report. """
    if files_model.rowCount() == 0:
        return []
    rows, _ = reread_annotation_files(parent, files_model, sleep_stages_needed, annotation_file_needed)
    return [{key: row[key] for key in ("File", "Problem", "What to do")} for row in rows if row["Kind"] == "Problem"]


def file_without_sleep_stages(files_model):
    """ The first file of the list without sleep stages, from the facts of its annotations, or None. """
    for row in range(files_model.rowCount()):
        item = files_model.item(row, 0)
        facts = item.data(FACTS_ROLE)
        if facts is not None and not facts['stages_scored']:
            return item.data(Qt.UserRole + 1)
    return None


def confirm_run_with_problems(parent, problems, n_files):
    """ The question at "Run" when files have a problem in their annotations (read_problems_for_run): a table
        of these files with what to do, "Continue anyway" and "Cancel". No window without problem.
        Asked once the settings of all the steps are valid (on_confirm_run), so no other message follows.
        Returns True to run. """
    if not problems:
        return True
    # Imported here: the widgets of Snooz are needed only when "Run" is clicked
    import pandas as pd
    from widgets.TableDialog import TableDialog

    n_problem_files = len(set(row["File"] for row in problems))
    they, them = ("It", "it") if n_problem_files == 1 else ("They", "them")
    message = (f"{_count_text(n_problem_files, n_files)} {they} may stop with an error during the run. "
               f"Click “Cancel” to fix {them} first, or “Continue anyway” to run with {them}.")
    table = TableDialog(df=pd.DataFrame(problems, columns=["File", "Problem", "What to do"]),
                        title="Annotation files with a problem", message=message, showDownloadButton=True,
                        showConfirmationButtons=True)
    table.ok_pushbutton.setText("Continue anyway")
    return table.exec_() == QtWidgets.QDialog.Accepted
