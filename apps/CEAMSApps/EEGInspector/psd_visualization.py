"""PSD visualization components"""

import os
from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from .constants import PSD_FMAX_HZ
from .mne_theme import style_psd, themed_plots

class PSDVisualizer:
    """Handles PSD plotting and visualization"""
    
    def __init__(self, parent_widget):
        self.parent = parent_widget
        self.psd_plot = None
        self.canvas_psd = None

    def cleanup(self):
        """Clean up PSD visualizer resources"""
        # Close PSD plot
        if self.psd_plot:
            try:
                if hasattr(self.psd_plot, 'close'):
                    self.psd_plot.close()
                elif hasattr(self.psd_plot, 'fig'):
                    import matplotlib.pyplot as plt
                    plt.close(self.psd_plot.fig)
            except Exception:
                pass
            self.psd_plot = None
        
        # Clear canvas
        if self.canvas_psd:
            try:
                self.canvas_psd.deleteLater()
            except Exception:
                pass
            self.canvas_psd = None

    def setup_psd_plot(self, epochs, cutoff_freq):
        """Setup PSD visualization"""
        if not epochs:
            return

        # Plot Power Spectral Density, in the look of the pictures of the tools
        max_freq_to_plot = min(PSD_FMAX_HZ, cutoff_freq)
        self.psd_plot, colors = self._plot_psd(epochs)
        # The epochs of a plot in the colors of the dark theme: the picture saved is drawn again in the colors of the
        # light theme
        self._psd_epochs = epochs if colors["dark"] else None
        self.canvas_psd = FigureCanvas(self.psd_plot.canvas.figure)

        # Setup canvas in placeholder
        placeholder4 = self.parent.findChild(QWidget, "figure_placeholder4")
        self._setup_canvas_in_placeholder(placeholder4, self.canvas_psd)

    def _plot_psd(self, epochs, light=False):
        """ The PSD of the epochs in the look of the pictures of the tools (light: in the colors of the light theme),
            and its colors. """
        with themed_plots(light) as colors:
            psd_plot = epochs.plot_psd(fmax=PSD_FMAX_HZ, exclude=['VREF'], show=False, color=colors["link"])
        style_psd(psd_plot, colors)
        return psd_plot, colors

    def save_psd(self, output_path):
        """Save the current PSD figure to output_path (e.g. subject_PSD.png)."""
        figure = None
        if self.canvas_psd is not None:
            figure = self.canvas_psd.figure
        elif self.psd_plot is not None and hasattr(self.psd_plot, 'canvas'):
            figure = self.psd_plot.canvas.figure

        if figure is None:
            raise RuntimeError("No PSD figure available to save.")

        os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
        if getattr(self, "_psd_epochs", None) is not None:
            # Shown in the colors of the dark theme: the picture saved has the colors of the light theme (white
            # background), drawn again for the file
            import matplotlib.pyplot as plt
            light_figure, _ = self._plot_psd(self._psd_epochs, light=True)
            # The size of the figure shown, as on the light theme
            light_figure.set_size_inches(figure.get_size_inches())
            try:
                light_figure.savefig(output_path, dpi=150, bbox_inches='tight')
            finally:
                plt.close(light_figure)
            return
        figure.savefig(output_path, dpi=150, bbox_inches='tight')

    def _setup_canvas_in_placeholder(self, placeholder, canvas):
        """Setup canvas widget in placeholder"""
        if placeholder.layout() is None:
            layout = QVBoxLayout()
            placeholder.setLayout(layout)
        else:
            layout = placeholder.layout()
            while layout.count():
                child = layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()

        layout.addWidget(canvas)
