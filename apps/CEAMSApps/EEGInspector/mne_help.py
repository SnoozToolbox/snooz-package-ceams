"""
@ CIUSSS DU NORD-DE-L'ILE-DE-MONTREAL – 2024
See the file LICENCE for full license details.
"""
"""
    The help of an MNE browser (its keyboard shortcuts and mouse actions) in a dialog of the app, in place of the help
    window of MNE: the "Help" button of the pages and the key "?" of the plots. The texts are the ones of MNE (the help
    of the version of MNE installed); when MNE does not give them, the help window of MNE opens.
"""
import html

from qtpy.QtCore import Qt
from qtpy.QtWidgets import QDialog, QDialogButtonBox, QFrame, QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget


def _sections(figure):
    """ The sections of the help of MNE: [(title, [(keys, description), ...]), ...]. """
    sections = []
    for keys, description in figure._get_help_text().items():
        if description is None:
            continue
        if keys.startswith("_"):
            sections.append((keys[1:].capitalize(), []))
        elif sections:
            sections[-1][1].append((keys, description))
    return [section for section in sections if section[1]]


def _card(title, rows):
    """ A section of the help: its title, then a key (bold) and its action on each row. """
    frame = QFrame()
    frame.setFrameShape(QFrame.Shape.StyledPanel)
    frame.setFrameShadow(QFrame.Shadow.Raised)
    grid = QGridLayout(frame)
    grid.setContentsMargins(10, 10, 10, 10)
    grid.setHorizontalSpacing(16)
    grid.setVerticalSpacing(6)
    grid.addWidget(QLabel(f"<b>{html.escape(title, quote=False)}</b>"), 0, 0, 1, 2)
    for row, (keys, description) in enumerate(rows, 1):
        grid.addWidget(QLabel(f"<b>{html.escape(keys, quote=False)}</b>"), row, 0, Qt.AlignmentFlag.AlignTop)
        # The actions of MNE start with a capital letter, except one ("add annotation (in annotation mode)")
        description = description.strip()
        action = QLabel(description[:1].upper() + description[1:])
        action.setTextFormat(Qt.TextFormat.PlainText)
        grid.addWidget(action, row, 1, Qt.AlignmentFlag.AlignTop)
    grid.setColumnStretch(1, 1)
    return frame


class MNEHelpDialog(QDialog):
    """ The keyboard shortcuts and mouse actions of a plot, its sections in cards on two columns. """
    def __init__(self, sections, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Help")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)
        layout.addWidget(QLabel("<b>Keyboard shortcuts and mouse actions of the plot</b>"))
        columns = QHBoxLayout()
        columns.setSpacing(16)
        half = (len(sections) + 1) // 2
        for column_sections in (sections[:half], sections[half:]):
            column = QVBoxLayout()
            column.setSpacing(16)
            for title, rows in column_sections:
                column.addWidget(_card(title, rows))
            column.addStretch(1)
            columns.addLayout(column, 1)
        layout.addLayout(columns)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)


def show_help(figure):
    """ Shows the help of the MNE browser figure, above the window of the plot. The dialog stays open while the plot
        is used, as the help window of MNE. """
    dialog = getattr(figure, "_snooz_help_dialog", None)
    if dialog is None:
        try:
            sections = _sections(figure)
        except (AttributeError, KeyError, TypeError):
            sections = None
        if not sections:
            # The help window of MNE
            toggle_help = getattr(type(figure), "_toggle_help_fig", None)
            if toggle_help is not None:
                toggle_help(figure, None)
            return
        canvas = getattr(figure, "canvas", None)
        dialog = MNEHelpDialog(sections, canvas if isinstance(canvas, QWidget) else None)
        figure._snooz_help_dialog = dialog
    dialog.show()
    dialog.raise_()
    dialog.activateWindow()
