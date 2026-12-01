"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2024
See the file LICENCE for full license details.
"""
"""
    Example pictures of Visualize Slow Waves: vector pictures (SVG) of the pictures that the module Slow Wave Pics
    Generator saves, made from its outputs for recordings of the Montreal Archive of Sleep Studies (MASS). Each
    picture has the axes, the curves, the shaded areas of the STD and the legend of the picture of the module, without
    its title. The pictures are in the colors of the light theme of Snooz (text #333333, the first color of the
    pictures #2f5a93, the link color, and the second #d62728); they are drawn in the colors of the theme (as the
    drawings of Detect EEG Artifacts and Classify Slow Waves), sharp on every screen.
    Used by the introduction (SWImages) and by the step Output Files.
"""
import os

from qtpy import QtCore, QtGui, QtSvg

TEXT, FIRST, SECOND = "#333333", "#2f5a93", "#d62728"


def themed_svg(path, palette):
    """ The vector picture of the file path, in the colors of the palette: the text color and the link color of the
        theme, and a red that reads on light and dark backgrounds. """
    with open(path, encoding="utf-8") as file:
        svg = file.read()
    dark = palette.color(QtGui.QPalette.ColorRole.Base).lightness() < 128
    colors = {TEXT: palette.color(QtGui.QPalette.ColorRole.Text).name(),
              FIRST: palette.color(QtGui.QPalette.ColorRole.Link).name(),
              SECOND: "#f87171" if dark else SECOND}
    for light, color in colors.items():
        svg = svg.replace(light, color)
    return svg


class SvgPicture(QtCore.QObject):
    """ Paints a vector picture on its label when the label is painted, at the size of the picture. The picture is
        drawn once in an image, again when the screen or the colors change. The label has no picture. """
    def __init__(self, label, path):
        super().__init__(label)
        self._path = path
        self._image = None
        self._image_key = None
        label.setPixmap(QtGui.QPixmap())
        size = QtSvg.QSvgRenderer(path).defaultSize()
        label.setFixedSize(size.width(), size.height())
        label.installEventFilter(self)

    def eventFilter(self, label, event):
        if event.type() == QtCore.QEvent.Type.Paint:
            palette = label.palette()
            ratio = label.devicePixelRatioF()
            key = (label.width(), label.height(), ratio,
                   tuple(palette.color(role).rgba() for role in (QtGui.QPalette.ColorRole.Text,
                                                                 QtGui.QPalette.ColorRole.Base,
                                                                 QtGui.QPalette.ColorRole.Link)))
            if key != self._image_key:
                renderer = QtSvg.QSvgRenderer(QtCore.QByteArray(themed_svg(self._path, palette).encode("utf-8")))
                image = QtGui.QImage(round(label.width() * ratio), round(label.height() * ratio),
                                     QtGui.QImage.Format.Format_ARGB32_Premultiplied)
                image.setDevicePixelRatio(ratio)
                image.fill(QtCore.Qt.GlobalColor.transparent)
                painter = QtGui.QPainter(image)
                painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
                renderer.render(painter, QtCore.QRectF(0, 0, label.width(), label.height()))
                painter.end()
                self._image, self._image_key = image, key
            painter = QtGui.QPainter(label)
            painter.drawImage(QtCore.QPointF(0, 0), self._image)
            painter.end()
            return True
        return super().eventFilter(label, event)


def picture_path(step_file, name):
    """ The path of the vector picture name, in the folder of the step (step_file: __file__ of the step). """
    return os.path.join(os.path.dirname(os.path.abspath(step_file)), name)
