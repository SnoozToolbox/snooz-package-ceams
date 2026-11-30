"""
@ CIUSSS DU NORD-DE-L'ILE-DE-MONTREAL – 2024
See the file LICENCE for full license details.
"""
"""
    The plots of MNE (signals, epochs, PSD) in the look of the pictures of the tools, on the light and dark themes of
    Snooz: the font of Snooz (Inter), the background and the texts of the theme, a light frame and grid, the traces in
    the text color, the bad channels and epochs in red, flat scrollbars with the part shown in the link color. The
    Help button of MNE is replaced by a button of the app (mne_help.py).

    MNE takes the colors and the font of a figure from matplotlib (rcParams) when it creates the figure, and the
    colors of the traces from its defaults (mne.defaults.DEFAULTS["color"]): both are set while the figure is created
    (themed_plots), then put back, so the other plots of Snooz keep the settings of matplotlib. The rest is set on the
    figure once it is created (style_browser, style_psd). A part that this version of MNE does not have keeps the
    look of MNE.
"""
from contextlib import contextmanager

from qtpy.QtGui import QColor, QGuiApplication, QPalette

FAMILY = "Inter"
# The size of the texts, in pixels (the size of the code texts of Snooz: Inter is smaller than the font of MNE)
TEXT_PX = 14
# The axes and the grid: shares of the text color, as the pictures of the tools
MUTED, GRID = 150 / 255, 36 / 255
# The channels in the scrollbar, and the part shown
SCROLL_ALPHA, SELECTION_ALPHA = 0.25, 0.35
# The colors of the light theme of Snooz (its tokens surface, text and link): the pictures saved in files have the
# light look on every theme
LIGHT_THEME = {"background": "#ffffff", "text": "#333333", "link": "#2f5a93"}

# Inter registered in matplotlib, or "" when its files are not found (the font of matplotlib)
_font_family = None


def _mix(color_a, color_b, share_b):
    """ The color between color_a and color_b, share_b of color_b. """
    a, b = QColor(color_a), QColor(color_b)
    return QColor(round(a.red() + (b.red() - a.red()) * share_b), round(a.green() + (b.green() - a.green()) * share_b),
                  round(a.blue() + (b.blue() - a.blue()) * share_b)).name()


def plot_colors(light=False):
    """ The colors of the plots, from the theme of Snooz; light: the colors of the light theme (pictures saved). """
    if light:
        base, text, link = LIGHT_THEME["background"], LIGHT_THEME["text"], LIGHT_THEME["link"]
    else:
        palette = QGuiApplication.palette()
        base = palette.color(QPalette.ColorRole.Base).name()
        text = palette.color(QPalette.ColorRole.Text).name()
        link = palette.color(QPalette.ColorRole.Link).name()
    dark = QColor(base).lightness() < 128
    return {"dark": dark, "background": base, "text": text, "muted": _mix(base, text, MUTED),
            "grid": _mix(base, text, GRID), "link": link,
            # The red of the pictures of the tools, lighter on the dark theme
            "bad": "#f87171" if dark else "#d62728",
            "button": base, "button_hover": _mix(base, text, 0.08), "button_border": _mix(base, text, 0.3)}


def font_family():
    """ The font of Snooz for matplotlib: its files are registered the first time. """
    global _font_family
    if _font_family is None:
        _font_family = ""
        try:
            import config
            from matplotlib import font_manager
            for style in ("Regular", "Bold"):
                path = config.app_context.get_resource(f"fonts/{FAMILY}/{FAMILY}-{style}.ttf")
                font_manager.fontManager.addfont(path)
            _font_family = FAMILY
        except (ImportError, AttributeError, OSError, RuntimeError):
            pass
    return _font_family


@contextmanager
def themed_plots(light=False):
    """ Creates the MNE figures in the look of the tools: yields the colors of the plots (light: in the colors of the
        light theme). """
    from matplotlib import rc_context, rcParams
    from mne import defaults
    colors = plot_colors(light)
    rc = {"figure.facecolor": colors["background"], "axes.facecolor": colors["background"],
          "axes.edgecolor": colors["muted"], "axes.labelcolor": colors["muted"], "axes.linewidth": 0.8,
          "axes.titlesize": "medium", "text.color": colors["text"], "xtick.color": colors["muted"],
          "ytick.color": colors["muted"], "grid.color": colors["grid"], "grid.linewidth": 0.8,
          "font.size": TEXT_PX * 72 / rcParams["figure.dpi"]}
    if font_family():
        rc["font.family"] = font_family()
    trace_colors = dict(defaults.DEFAULTS["color"])
    try:
        defaults.DEFAULTS["color"].update({channel_type: colors["text"] for channel_type in trace_colors})
        with rc_context(rc):
            yield colors
    finally:
        defaults.DEFAULTS["color"].clear()
        defaults.DEFAULTS["color"].update(trace_colors)


def style_browser(figure, colors, show_help=None, hide_help_button=True):
    """ The parts of an MNE browser (signals, epochs) that MNE does not take from matplotlib, in the look of the
        tools: the bad epochs in red, the boundaries of the epochs, the scrollbars and the scale bars.

        show_help(figure) replaces the help window of MNE (key "?" and its Help button); the Help button of MNE is
        hidden (the app has its own) or in the look of the buttons of Snooz (hide_help_button False).
    """
    browser = getattr(figure, "mne", None)
    if browser is None:
        return
    ax_main = getattr(browser, "ax_main", None)
    ax_hscroll = getattr(browser, "ax_hscroll", None)
    ax_vscroll = getattr(browser, "ax_vscroll", None)
    if getattr(browser, "is_epochs", False):
        browser.epoch_color_bad = colors["bad"]
        # The boundaries of the epochs: thin dashes in the color of the frame (2 px dashes of the frame color in MNE)
        if ax_main is not None:
            ax_main.grid(True, axis="x", which="major", color=colors["muted"], linewidth=0.8, linestyle=(0, (4, 3)))
        if ax_hscroll is not None:
            ax_hscroll.grid(True, axis="x", which="major", color=colors["grid"], linewidth=0.8, linestyle="solid",
                            alpha=1)
    # The scrollbars: the part shown in the link color (thick frames in MNE), the channels light, the bad channels
    # and epochs in red above the part shown, without lines between them
    for axes, selection in _scrollbars(browser):
        for patch in axes.patches:
            if patch is not selection:
                patch.set_linewidth(0)
                patch.set_antialiased(False)
        selection.set_facecolor(colors["link"])
        selection.set_edgecolor(colors["link"])
        selection.set_linewidth(1)
        selection.set_alpha(SELECTION_ALPHA)
    _mark_scrollbars(browser, colors)
    toggle_bad_channel = getattr(figure, "_toggle_bad_channel", None)
    if toggle_bad_channel is not None:
        def _toggle_bad_channel(idx):
            toggle_bad_channel(idx)
            _mark_scrollbars(browser, colors)
        figure._toggle_bad_channel = _toggle_bad_channel
    # The scale bars, drawn again by MNE at each redraw: in the link color and the font of Snooz (purple in MNE)
    draw_scalebar = getattr(figure, "_draw_one_scalebar", None)
    if draw_scalebar is not None and hasattr(browser, "scalebars") and hasattr(browser, "scalebar_texts"):
        def _draw_one_scalebar(x, y, ch_type):
            draw_scalebar(x, y, ch_type)
            bar, text = browser.scalebars.get(ch_type), browser.scalebar_texts.get(ch_type)
            for item in (bar, text):
                if item is not None:
                    item.set_color(colors["link"])
            if text is not None and font_family():
                text.set_fontfamily(font_family())
        figure._draw_one_scalebar = _draw_one_scalebar
    # The help: a dialog of the app in place of the help window of MNE
    button_help = getattr(browser, "button_help", None)
    if show_help is not None and hasattr(figure, "_toggle_help_fig"):
        figure._toggle_help_fig = lambda event=None: show_help(figure)
        if hide_help_button and button_help is not None:
            button_help.ax.set_visible(False)
            button_help.set_active(False)
            # The key "z" shows the scrollbars and the buttons again: the Help button of MNE stays hidden
            toggle_scrollbars = getattr(figure, "_toggle_scrollbars", None)
            if toggle_scrollbars is not None:
                def _toggle_scrollbars():
                    toggle_scrollbars()
                    button_help.ax.set_visible(False)
                figure._toggle_scrollbars = _toggle_scrollbars
    style_buttons(figure, colors)
    if hasattr(figure, "_redraw"):
        figure._redraw(update_data=False)


def _scrollbars(browser):
    """ The scrollbars of an MNE browser: [(axes, the patch of the part shown), ...]. """
    scrollbars = []
    for axes_name, selection_name in (("ax_vscroll", "vsel_patch"), ("ax_hscroll", "hsel_patch")):
        axes, selection = getattr(browser, axes_name, None), getattr(browser, selection_name, None)
        if axes is not None and selection is not None:
            scrollbars.append((axes, selection))
    return scrollbars


def _mark_scrollbars(browser, colors):
    """ The bad channels and epochs in red above the part shown, the other channels light (the epochs that are not
        bad have no color). MNE colors the patch of a channel when it is marked bad or good again. """
    from matplotlib.colors import to_rgb
    bad = to_rgb(colors["bad"])
    for axes, selection in _scrollbars(browser):
        for patch in axes.patches:
            if patch is selection:
                continue
            marked = patch.get_facecolor()[3] > 0 and to_rgb(patch.get_facecolor()) == bad
            if axes is getattr(browser, "ax_vscroll", None):
                patch.set_alpha(1 if marked else SCROLL_ALPHA)
                patch.set_zorder(selection.get_zorder() + 1 if marked else 0)
            else:
                patch.set_zorder(selection.get_zorder() + 1)


def style_buttons(figure, colors):
    """ The buttons of an MNE browser (Help, Prj) in the look of the buttons of Snooz (light gray in MNE). """
    browser = getattr(figure, "mne", None)
    for name in ("button_help", "button_proj"):
        button = getattr(browser, name, None)
        if button is None:
            continue
        button.color = colors["button"]
        button.hovercolor = colors["button_hover"]
        button.ax.set_facecolor(colors["button"])
        for spine in button.ax.spines.values():
            spine.set_edgecolor(colors["button_border"])
            spine.set_linewidth(1)
        button.label.set_color(colors["text"])


def style_psd(figure, colors):
    """ A PSD of MNE in the look of the pictures of the tools: the frame on the left and at the bottom, a light grid,
        the lines in the link color (MNE draws them black when the channels have no position; its spatial colors are
        kept). """
    from matplotlib.colors import to_rgb
    black = (0.0, 0.0, 0.0)
    for axes in figure.axes:
        for side in ("top", "right"):
            axes.spines[side].set_visible(False)
        axes.grid(True, color=colors["grid"], linestyle="solid", linewidth=0.8)
        # The grid under the lines (MNE draws the lines at the order 1, above the grid of matplotlib at 1.5)
        axes.set_axisbelow(True)
        for line in axes.get_lines():
            if to_rgb(line.get_color()) == black:
                line.set_color(colors["link"])
