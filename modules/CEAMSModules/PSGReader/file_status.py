"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Status of the annotations of each file in the list of the "Input Files" step.
    A round mark drawn by the code in the colors of the theme, a check when there is nothing to
    report, an exclamation mark for a note and a cross for a problem. The tooltip of the file
    gives its path, what was found and, for each problem or note, what to do.
"""
import os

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
    """ The problems and notes of a file: those of its annotations, and the format of its
        annotation file when "Annotation report" found a problem. """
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
               "do, or open “Annotation report” for the whole list.")
    # The table of the marks starts on its own line, without a line break after the title
    return f"<b>Annotation check</b>{marks}", ("warning" if n_problems else "info"), tooltip


def follow_annotation_summary(frame, label, files_model, sleep_stages_checked=lambda: True):
    """ Keep the callout under the list of files up to date when files are added, removed or checked. It is
        hidden without files, blue (info) without problem and amber (warning) with a problem.
        The update waits for the end of the current event, so adding many files updates it once.
        sleep_stages_checked : a function, since a tool can change it (scored or unscored detection). """
    timer = QtCore.QTimer(label)
    timer.setSingleShot(True)
    timer.setInterval(0)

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
    for signal in (files_model.rowsInserted, files_model.rowsRemoved, files_model.modelReset, files_model.dataChanged):
        signal.connect(lambda *args: timer.start())
    update()
    return timer


def check_annotation_files(parent, files_model, sleep_stages_needed=True, annotation_file_needed=None):
    """ "Annotation report" of the "Input Files" step: the problems and notes of the
        annotations of each file in a table, with the format of each annotation file (checks of
        "Validate Snooz Annotation File"). The marks of the files show the format problems found. """
    # Imported here: the widgets of Snooz are needed only when the button is clicked
    import pandas as pd
    from widgets.TableDialog import TableDialog
    from widgets.WarningDialog import WarningDialog
    from CEAMSModules.PSGReader.annotation_check import check_tsv_file, tsv_format_issue

    n_files = files_model.rowCount()
    if n_files == 0:
        WarningDialog("Add files before checking their annotation files.")
        return
    progress = QtWidgets.QProgressDialog("Reading the annotation files...", None, 0, n_files, parent)
    progress.setWindowModality(Qt.ApplicationModal)
    progress.setMinimumDuration(0)
    progress.show()
    rows = []
    files_with_problems = set()
    for row in range(n_files):
        progress.setValue(row)
        item = files_model.item(row, 0)
        filename = item.data(Qt.UserRole + 1)
        facts = item.data(FACTS_ROLE)
        if facts is None:
            continue
        facts['format_issue'] = None
        if facts.get('annotation_file') is not None:
            facts['format_issue'] = tsv_format_issue(facts['annotation_file'], check_tsv_file(facts['annotation_file']))
        issues = apply_status(item, facts, sleep_stages_needed, annotation_file_needed)
        if status_level(issues) == PROBLEM:
            files_with_problems.add(filename)
        for issue in issues:
            rows.append({"File": os.path.basename(filename),
                         "Kind": "Problem" if issue['level'] == PROBLEM else "Note",
                         "Problem": issue['problem'],
                         "What to do": issue['action']})
    progress.setValue(n_files)
    progress.close()
    if len(rows) == 0:
        QtWidgets.QMessageBox.information(parent, "Annotation report",
            f"The annotations look valid for the {n_files} files." if n_files > 1 else "The annotations look valid.")
        return
    n_problems = len(files_with_problems)
    message = (f"{n_problems} of the {n_files} files {'has' if n_problems == 1 else 'have'} a problem. "
               if n_problems else f"No problem in the {n_files} files, only notes. ")
    message += "The tooltip of each file in the list gives its problems too."
    table = TableDialog(df=pd.DataFrame(rows, columns=["File", "Kind", "Problem", "What to do"]),
                        title="Annotation report", message=message, showDownloadButton=True)
    table.exec_()
