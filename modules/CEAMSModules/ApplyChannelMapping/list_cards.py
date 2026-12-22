"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The cards of the lists of channel names and recordings, in the settings view of this module and in the tool
    Map Channels to Modalities: the "?" of the tooltip of a title after a new count, and the help of a list to fix
    shown as an orange callout.
"""
from qtpy import QtGui, QtWidgets

# The margins of a callout, as in the forms
_CALLOUT_MARGINS = (14, 10, 14, 10)


def title_changed(label):
    """ To call after a new text of a title with a tooltip. The toolbox puts the "?" of the tooltip after the text and
        moves it when the label is resized: a count with one more digit can fit in the room left for the "?", the
        label then keeps its size and the "?" would cover the text, so the label is told as if it were resized. """
    QtWidgets.QApplication.sendEvent(label, QtGui.QResizeEvent(label.size(), label.size()))


def show_to_fix(frame, label, to_fix):
    """ The help of a list (label, in frame) in an orange callout when the list has rows to look at before the run
        (to_fix True), as a plain help when the list is empty. """
    variant = "warning" if to_fix else ""
    if frame.property("variant") == variant:
        return
    frame.setProperty("variant", variant)
    # In the callout, the text has the color of the other callouts
    label.setProperty("variant", "" if to_fix else "help")
    frame.layout().setContentsMargins(*(_CALLOUT_MARGINS if to_fix else (0, 0, 0, 0)))
    # The style sheet colors them from their variant: read again when it changes
    for widget in (frame, label):
        widget.style().unpolish(widget)
        widget.style().polish(widget)
