"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2024
See the file LICENCE for full license details.
"""
"""
    Illustration of the alignment references of Visualize Slow Waves, drawn by the code: a slow wave signal curve
    with its negative peak (NP), its zero-crossing point (ZC) and its positive peak (PP), as in the picture shown by
    the tool before (SW_signal_curve.png). Painted on a label in the colors of the theme (as the drawings of Detect
    EEG Artifacts and Classify Slow Waves).
"""
import numpy as np
from qtpy import QtCore, QtGui

WIDTH = 320
HEIGHT = 230
TITLE = "Slow wave signal curve"


def slow_wave_curve():
    """ A slow wave on a time axis from 0 to 1: a negative half-wave, then a smaller and wider positive one.
        Returns the time, the amplitude and the time of the negative peak, of the zero crossing between the two
        peaks and of the positive peak. """
    time = np.linspace(0, 1, 400)
    amplitude = -np.exp(-((time - 0.30) / 0.10) ** 2) + 0.6 * np.exp(-((time - 0.62) / 0.13) ** 2)
    i_np, i_pp = int(np.argmin(amplitude)), int(np.argmax(amplitude))
    between = amplitude[i_np:i_pp + 1]
    i_zc = i_np + int(np.argmax(between >= 0))
    # The zero crossing, between two samples
    t0, t1, a0, a1 = time[i_zc - 1], time[i_zc], amplitude[i_zc - 1], amplitude[i_zc]
    t_zc = t0 + (0 - a0) * (t1 - t0) / (a1 - a0)
    return time, amplitude, (time[i_np], amplitude[i_np]), (t_zc, 0.0), (time[i_pp], amplitude[i_pp])


def drawing_colors(palette):
    """ The curve in the link color of the theme, the reference points in an orange that reads on light and dark
        backgrounds. """
    link = palette.color(QtGui.QPalette.ColorRole.Link)
    dark = palette.color(QtGui.QPalette.ColorRole.Base).lightness() < 128
    return link, QtGui.QColor("#f0a040" if dark else "#d9730d")


def draw_alignment(painter, width, height, palette, font):
    """ Draw the title, the baseline, the slow wave and its three reference points with their names. """
    time, amplitude, negative_peak, zero_crossing, positive_peak = slow_wave_curve()
    painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
    small = QtGui.QFont(font)
    small.setPixelSize(13)
    painter.setFont(small)
    line_height = QtGui.QFontMetrics(small).height()

    text = palette.color(QtGui.QPalette.ColorRole.Text)
    muted = QtGui.QColor(text)
    muted.setAlpha(120)
    curve_color, point_color = drawing_colors(palette)

    left, right = 16.0, width - 16.0
    top = line_height + 2 * line_height + 4
    bottom = height - line_height - 10.0
    a_min, a_max = amplitude.min(), amplitude.max()

    def to_point(t, a):
        x = left + t * (right - left)
        y = top + (a_max - a) / (a_max - a_min) * (bottom - top)
        return QtCore.QPointF(x, y)

    # The title
    painter.setPen(QtGui.QPen(text))
    painter.drawText(QtCore.QRectF(0, 0, width, line_height), QtCore.Qt.AlignmentFlag.AlignLeft, TITLE)

    # The baseline (zero) and the vertical line of the zero crossing, dashed
    dash = QtGui.QPen(muted, 1.0, QtCore.Qt.PenStyle.DashLine)
    painter.setPen(dash)
    painter.drawLine(to_point(0, 0), to_point(1, 0))
    painter.drawLine(to_point(zero_crossing[0], a_max), to_point(zero_crossing[0], a_min))

    # The slow wave
    path = QtGui.QPainterPath(to_point(time[0], amplitude[0]))
    for t, a in zip(time[1:], amplitude[1:]):
        path.lineTo(to_point(t, a))
    painter.setPen(QtGui.QPen(curve_color, 2.0))
    painter.drawPath(path)

    # The reference points: a cross and the name, under the negative peak, above the others
    for name, (t, a), above in (("NP", negative_peak, False), ("ZC", zero_crossing, True),
                                ("PP", positive_peak, True)):
        center = to_point(t, a)
        painter.setPen(QtGui.QPen(point_color, 2.0))
        painter.drawLine(QtCore.QPointF(center.x() - 5, center.y()), QtCore.QPointF(center.x() + 5, center.y()))
        painter.drawLine(QtCore.QPointF(center.x(), center.y() - 5), QtCore.QPointF(center.x(), center.y() + 5))
        painter.setPen(QtGui.QPen(text))
        if name == "ZC":
            box = QtCore.QRectF(center.x() - 34, center.y() - line_height - 4, 30, line_height)
            align = QtCore.Qt.AlignmentFlag.AlignRight
        elif above:
            box = QtCore.QRectF(center.x() - 30, center.y() - line_height - 6, 60, line_height)
            align = QtCore.Qt.AlignmentFlag.AlignCenter
        else:
            box = QtCore.QRectF(center.x() - 30, center.y() + 6, 60, line_height)
            align = QtCore.Qt.AlignmentFlag.AlignCenter
        painter.drawText(box, align, name)


class AlignmentDrawing(QtCore.QObject):
    """ Paints the illustration of the alignment references on its label when the label is painted: sharp on every
        screen and in the colors of the theme. The label has no picture. """
    def __init__(self, label, width=WIDTH, height=HEIGHT):
        super().__init__(label)
        label.setPixmap(QtGui.QPixmap())
        label.setFixedSize(width, height)
        label.installEventFilter(self)

    def eventFilter(self, label, event):
        if event.type() == QtCore.QEvent.Type.Paint:
            painter = QtGui.QPainter(label)
            draw_alignment(painter, label.width(), label.height(), label.palette(), label.font())
            painter.end()
            return True
        return super().eventFilter(label, event)
