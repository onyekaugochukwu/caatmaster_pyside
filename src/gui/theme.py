"""
CaatMaster design tokens and themes: the single source of truth for colour,
spacing, radius and typography.

There are four selectable themes (Settings > General > Appearance):

- ``fluent_light``  Calm, Windows 11-native light theme (default)
- ``fluent_dark``   The same design in dark
- ``studio_dark``   Dense, keyboard-first dark theme with a teal accent
- ``ledger``        Warm "audit workpaper" paper tones with serif headings

Every widget-level stylesheet builds on the ``Colors`` / ``Radii`` /
``Typography`` classes below. ``apply_theme(name)`` overwrites their values
from the chosen theme's tokens, so it must run once at startup, *before* any
widget is created (main.py does this). Switching theme therefore takes effect
on restart, which Settings handles.

``get_stylesheet()`` returns the one application-wide QSS string loaded in
main.py; nothing else should call setStyleSheet() with a hardcoded palette.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict

FONTS_DIR = Path(__file__).resolve().parent.parent.parent / "resources" / "fonts"
DEFAULT_THEME = "fluent_light"
SETTINGS_KEY = "ui/theme"


def load_bundled_fonts() -> bool:
    """Register the bundled fonts (Inter for UI, JetBrains Mono for code and
    figures, Source Serif 4 for the Ledger theme's headings) with Qt's font
    database so the app renders identically on every OS. Call once, after
    QApplication exists and before the stylesheet is applied. Returns whether
    every file loaded; the font stacks below fall back to system fonts if not."""
    from PySide6.QtGui import QFontDatabase

    ok = True
    for name in ("Inter-Variable.ttf", "Inter-Italic-Variable.ttf",
                 "JetBrainsMono-Variable.ttf", "SourceSerif4-Variable.ttf"):
        path = FONTS_DIR / name
        if path.exists():
            ok &= QFontDatabase.addApplicationFont(str(path)) != -1
        else:
            ok = False
    return ok


class Colors:
    # Values are overwritten by apply_theme(); these are the fluent_light tokens.
    # Backgrounds
    BG_APP = "#f6f7f9"            # window background behind cards and panels
    BG_CHROME = "#ffffff"         # top bar, navigation rail, side panels
    BG_PRIMARY = "#ffffff"        # surface: content, dialogs, grid
    BG_SECONDARY = "#f4f5f7"      # headers, alternate rows, muted panels
    BG_TERTIARY = "#eceef1"       # hover
    BG_PRESSED = "#e3e6ea"        # pressed
    BG_SELECTED = "#eeeefc"       # selected row/item, tinted toward the accent
    BG_SELECTED_STRONG = "#e0e0fa"  # selected + hover

    # Borders / dividers
    BORDER = "#e5e7eb"
    BORDER_STRONG = "#d1d5db"

    # Text
    TEXT_PRIMARY = "#0f1115"
    TEXT_SECONDARY = "#59616e"
    TEXT_TERTIARY = "#6b7280"
    TEXT_DISABLED = "#a1a7b0"
    TEXT_ON_ACCENT = "#ffffff"

    # Accent
    ACCENT = "#5b5bd6"
    ACCENT_HOVER = "#4b4bc4"
    ACCENT_PRESSED = "#3f3fb0"
    ACCENT_SOFT = "#eeeefc"

    # Semantic. _SOFT variants are tinted backgrounds for chips and labels.
    SUCCESS = "#15803d"
    SUCCESS_HOVER = "#116b33"
    SUCCESS_SOFT = "#e7f6ec"
    WARNING = "#92400e"
    WARNING_STRONG = "#d97706"
    WARNING_SOFT = "#fef3c7"
    DANGER = "#dc2626"
    DANGER_HOVER = "#b91c1c"
    DANGER_SOFT = "#fdecec"

    # Data-quality bar segments (column profiling)
    QUALITY_VALID = "#16a34a"
    QUALITY_ERROR = "#dc2626"
    QUALITY_EMPTY = "#d1d5db"

    # Overlays
    SCRIM = "rgba(15, 17, 21, 80)"

    # Code editor (SQL, expressions)
    CODE_KEYWORD = "#7c3aed"
    CODE_FUNCTION = "#0e7490"
    CODE_STRING = "#b45309"
    CODE_NUMBER = "#b45309"
    CODE_COMMENT = "#6b7280"
    CODE_PARAM = "#3f3fb0"
    CODE_PARAM_BG = "#eeeefc"
    CODE_GUTTER = "#9ca3af"
    CODE_CURRENT_LINE = "#f7f7fe"


class Spacing:
    XXS = 2
    XS = 4
    SM = 8
    MD = 12
    LG = 16
    XL = 20
    XXL = 24


class Radii:
    SM = 6
    MD = 8
    LG = 12


class Typography:
    # Inter, JetBrains Mono and Source Serif 4 are bundled (resources/fonts/).
    FONT_FAMILY = '"Inter", "Segoe UI", -apple-system, "Helvetica Neue", sans-serif'
    FONT_DISPLAY = FONT_FAMILY    # headings; the Ledger theme uses a serif
    FONT_MONO = '"JetBrains Mono", "Cascadia Mono", Consolas, "SF Mono", monospace'
    SIZE_SM = 11
    SIZE_MD = 12
    SIZE_LG = 13
    SIZE_XL = 16
    SIZE_XXL = 20


# ---------------------------------------------------------------------------
# Themes
# ---------------------------------------------------------------------------
_FLUENT_LIGHT: Dict[str, str] = {k: v for k, v in vars(Colors).items() if k.isupper()}

_FLUENT_DARK = dict(_FLUENT_LIGHT, **{
    "BG_APP": "#0d0f12", "BG_CHROME": "#15181c", "BG_PRIMARY": "#15181c", "BG_SECONDARY": "#1a1d22",
    "BG_TERTIARY": "#20242a", "BG_PRESSED": "#272c33", "BG_SELECTED": "#25264c", "BG_SELECTED_STRONG": "#2e3060",
    "BORDER": "#252930", "BORDER_STRONG": "#343a43",
    "TEXT_PRIMARY": "#e8eaed", "TEXT_SECONDARY": "#a1a9b4", "TEXT_TERTIARY": "#8e96a2", "TEXT_DISABLED": "#5b636e",
    "TEXT_ON_ACCENT": "#0d0f12",
    "ACCENT": "#8b8cf7", "ACCENT_HOVER": "#a0a1fa", "ACCENT_PRESSED": "#7071e0", "ACCENT_SOFT": "#25264c",
    "SUCCESS": "#4ade80", "SUCCESS_HOVER": "#22c55e", "SUCCESS_SOFT": "#14301f",
    "WARNING": "#fbd38d", "WARNING_STRONG": "#f5b544", "WARNING_SOFT": "#3a2a10",
    "DANGER": "#f87171", "DANGER_HOVER": "#ef4444", "DANGER_SOFT": "#3a1717",
    "QUALITY_VALID": "#4ade80", "QUALITY_ERROR": "#f87171", "QUALITY_EMPTY": "#343a43",
    "SCRIM": "rgba(0, 0, 0, 140)",
    "CODE_KEYWORD": "#c4b5fd", "CODE_FUNCTION": "#67e8f9", "CODE_STRING": "#fcd34d", "CODE_NUMBER": "#fcd34d",
    "CODE_COMMENT": "#7b8494", "CODE_PARAM": "#c3c4ff", "CODE_PARAM_BG": "#25264c",
    "CODE_GUTTER": "#4b5361", "CODE_CURRENT_LINE": "#1b1e24",
})

_STUDIO_DARK = dict(_FLUENT_DARK, **{
    "BG_APP": "#0b0d10", "BG_CHROME": "#101318", "BG_PRIMARY": "#0e1115", "BG_SECONDARY": "#101318",
    "BG_TERTIARY": "#171b21", "BG_PRESSED": "#1e232b", "BG_SELECTED": "#12302d", "BG_SELECTED_STRONG": "#17403b",
    "BORDER": "#1f242c", "BORDER_STRONG": "#2b323c",
    "TEXT_PRIMARY": "#d7dae0", "TEXT_SECONDARY": "#9aa3af", "TEXT_TERTIARY": "#8b93a1", "TEXT_DISABLED": "#4b5361",
    "TEXT_ON_ACCENT": "#04201c",
    "ACCENT": "#2dd4bf", "ACCENT_HOVER": "#5eead4", "ACCENT_PRESSED": "#14b8a6", "ACCENT_SOFT": "#12302d",
    "WARNING": "#fbbf24", "WARNING_STRONG": "#f59e0b", "WARNING_SOFT": "#2a2210",
    "QUALITY_EMPTY": "#2b323c",
    "CODE_KEYWORD": "#f472b6", "CODE_FUNCTION": "#67e8f9", "CODE_STRING": "#a3e635", "CODE_NUMBER": "#fbbf24",
    "CODE_COMMENT": "#6b7484", "CODE_PARAM": "#5eead4", "CODE_PARAM_BG": "#123b37",
    "CODE_GUTTER": "#4b5361", "CODE_CURRENT_LINE": "#151a21",
})

_LEDGER = dict(_FLUENT_LIGHT, **{
    "BG_APP": "#fbf8f3", "BG_CHROME": "#f6f1e8", "BG_PRIMARY": "#ffffff", "BG_SECONDARY": "#f8f4ec",
    "BG_TERTIARY": "#efe8db", "BG_PRESSED": "#e7decd", "BG_SELECTED": "#e6f0ea", "BG_SELECTED_STRONG": "#d6e8dd",
    "BORDER": "#e4dccd", "BORDER_STRONG": "#d3c8b4",
    "TEXT_PRIMARY": "#1c1a17", "TEXT_SECONDARY": "#5f594f", "TEXT_TERTIARY": "#6a6459", "TEXT_DISABLED": "#a39b8d",
    "TEXT_ON_ACCENT": "#ffffff",
    "ACCENT": "#1f6f54", "ACCENT_HOVER": "#185a44", "ACCENT_PRESSED": "#134636", "ACCENT_SOFT": "#e6f0ea",
    "SUCCESS": "#2f7d32", "SUCCESS_HOVER": "#256428", "SUCCESS_SOFT": "#e8f3e8",
    "WARNING": "#8a5a12", "WARNING_STRONG": "#b7791f", "WARNING_SOFT": "#fbf1df",
    "DANGER": "#a63a24", "DANGER_HOVER": "#8c2f1d", "DANGER_SOFT": "#f8e4de",
    "QUALITY_VALID": "#2f7d32", "QUALITY_ERROR": "#a63a24", "QUALITY_EMPTY": "#d3c8b4",
    "SCRIM": "rgba(28, 26, 23, 70)",
    "CODE_KEYWORD": "#1f6f54", "CODE_FUNCTION": "#8a5a12", "CODE_STRING": "#8a5a12", "CODE_NUMBER": "#8a5a12",
    "CODE_COMMENT": "#8c8577", "CODE_PARAM": "#1f6f54", "CODE_PARAM_BG": "#e5f0ea",
    "CODE_GUTTER": "#b3aa99", "CODE_CURRENT_LINE": "#fbf6ec",
})

THEMES: Dict[str, Dict] = {
    "fluent_light": {"label": "Fluent light", "dark": False, "colors": _FLUENT_LIGHT,
                     "radii": (6, 8, 12), "display": None,
                     "description": "Calm, Windows 11-native light theme"},
    "fluent_dark": {"label": "Fluent dark", "dark": True, "colors": _FLUENT_DARK,
                    "radii": (6, 8, 12), "display": None,
                    "description": "The same design in dark"},
    "studio_dark": {"label": "Studio dark", "dark": True, "colors": _STUDIO_DARK,
                    "radii": (4, 5, 8), "display": None,
                    "description": "Dense, keyboard-first dark theme with a teal accent"},
    "ledger": {"label": "Ledger", "dark": False, "colors": _LEDGER,
               "radii": (6, 8, 12), "display": '"Source Serif 4", Georgia, "Times New Roman", serif',
               "description": "Warm audit-workpaper tones with serif headings"},
}

_active = DEFAULT_THEME


def current_theme_name() -> str:
    """The theme saved in settings, or the default."""
    try:
        from core import app_settings
        name = app_settings.get(SETTINGS_KEY, DEFAULT_THEME)
    except Exception:
        name = DEFAULT_THEME
    return name if name in THEMES else DEFAULT_THEME


def save_theme_name(name: str) -> None:
    from core import app_settings
    if name not in THEMES:
        raise ValueError(f"Unknown theme '{name}'")
    app_settings.set(SETTINGS_KEY, name)


def active_theme() -> str:
    return _active


def is_dark() -> bool:
    return bool(THEMES[_active]["dark"])


def apply_theme(name: str) -> str:
    """Load a theme's tokens into Colors / Radii / Typography. Call before any
    widget is created. Returns the theme actually applied."""
    global _active
    if name not in THEMES:
        name = DEFAULT_THEME
    theme = THEMES[name]
    for key, value in theme["colors"].items():
        setattr(Colors, key, value)
    Radii.SM, Radii.MD, Radii.LG = theme["radii"]
    Typography.FONT_DISPLAY = theme["display"] or Typography.FONT_FAMILY
    _active = name
    return name


def apply_palette(app) -> None:
    """Set the QApplication palette from the active tokens so widgets the
    stylesheet does not reach (message boxes, native dialogs, tooltips)
    follow the theme too."""
    from PySide6.QtGui import QColor, QPalette
    from PySide6.QtWidgets import QToolTip

    c = Colors
    pal = QPalette()
    roles = {
        QPalette.Window: c.BG_APP, QPalette.WindowText: c.TEXT_PRIMARY,
        QPalette.Base: c.BG_PRIMARY, QPalette.AlternateBase: c.BG_SECONDARY,
        QPalette.Text: c.TEXT_PRIMARY, QPalette.Button: c.BG_PRIMARY,
        QPalette.ButtonText: c.TEXT_PRIMARY, QPalette.BrightText: c.DANGER,
        QPalette.Highlight: c.ACCENT, QPalette.HighlightedText: c.TEXT_ON_ACCENT,
        QPalette.ToolTipBase: c.TEXT_PRIMARY, QPalette.ToolTipText: c.BG_PRIMARY,
        QPalette.PlaceholderText: c.TEXT_TERTIARY, QPalette.Link: c.ACCENT,
        QPalette.Mid: c.BORDER_STRONG, QPalette.Midlight: c.BORDER, QPalette.Dark: c.BORDER_STRONG,
    }
    for role, value in roles.items():
        pal.setColor(role, QColor(value))
    for role in (QPalette.WindowText, QPalette.Text, QPalette.ButtonText):
        pal.setColor(QPalette.Disabled, role, QColor(c.TEXT_DISABLED))
    app.setPalette(pal)
    QToolTip.setPalette(pal)


# ---------------------------------------------------------------------------
# Small SVG icons the stylesheet needs (checkmark, chevrons), written once per
# theme to a cache folder because QSS can only load images from files.
# ---------------------------------------------------------------------------
def _icon_dir() -> Path:
    d = Path.home() / ".caatmaster" / "theme_cache" / _active
    d.mkdir(parents=True, exist_ok=True)
    return d


def _svg(name: str, path_d: str, color: str, stroke: float = 2.2) -> str:
    target = _icon_dir() / f"{name}.svg"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" '
           f'stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">'
           f'<path d="{path_d}"/></svg>')
    try:
        if not target.exists() or target.read_text(encoding="utf-8") != svg:
            target.write_text(svg, encoding="utf-8")
    except OSError:
        return ""
    return target.as_posix()


def get_stylesheet() -> str:
    """Return the single application-wide stylesheet, built from the active tokens."""
    c = Colors
    t = Typography
    r = Radii

    check = _svg("check", "M5 12.5l4.5 4.5L19 7.5", c.TEXT_ON_ACCENT, 3)
    down = _svg("chevron-down", "M6 9l6 6 6-6", c.TEXT_SECONDARY)
    up = _svg("chevron-up", "M6 15l6-6 6 6", c.TEXT_SECONDARY)
    down_dis = _svg("chevron-down-disabled", "M6 9l6 6 6-6", c.TEXT_DISABLED)

    return f"""
    * {{
        font-family: {t.FONT_FAMILY};
        outline: none;
    }}

    QMainWindow {{ background-color: {c.BG_APP}; color: {c.TEXT_PRIMARY}; }}
    QDialog {{ background-color: {c.BG_PRIMARY}; color: {c.TEXT_PRIMARY}; }}

    QWidget {{
        color: {c.TEXT_PRIMARY};
        font-size: {t.SIZE_MD}px;
    }}

    QLabel {{ background: transparent; color: {c.TEXT_PRIMARY}; }}
    QLabel:disabled {{ color: {c.TEXT_DISABLED}; }}

    /* ------------------------------------------------------------------ */
    /* Buttons                                                             */
    /* ------------------------------------------------------------------ */
    QPushButton {{
        background-color: {c.BG_PRIMARY};
        color: {c.TEXT_PRIMARY};
        border: 1px solid {c.BORDER_STRONG};
        border-radius: {r.MD}px;
        padding: 6px 14px;
        min-height: 18px;
        font-weight: 500;
    }}
    QPushButton:hover {{ background-color: {c.BG_TERTIARY}; }}
    QPushButton:pressed {{ background-color: {c.BG_PRESSED}; }}
    QPushButton:focus {{ border-color: {c.ACCENT}; }}
    QPushButton:disabled {{
        color: {c.TEXT_DISABLED};
        border-color: {c.BORDER};
        background-color: {c.BG_SECONDARY};
    }}
    QPushButton#PrimaryButton, QPushButton#SuccessButton {{
        background-color: {c.ACCENT};
        color: {c.TEXT_ON_ACCENT};
        border: 1px solid {c.ACCENT};
        font-weight: 600;
    }}
    QPushButton#PrimaryButton:hover, QPushButton#SuccessButton:hover {{ background-color: {c.ACCENT_HOVER}; border-color: {c.ACCENT_HOVER}; }}
    QPushButton#PrimaryButton:pressed, QPushButton#SuccessButton:pressed {{ background-color: {c.ACCENT_PRESSED}; }}
    QPushButton#DangerButton {{
        background-color: {c.DANGER};
        color: {c.TEXT_ON_ACCENT};
        border: 1px solid {c.DANGER};
        font-weight: 600;
    }}
    QPushButton#DangerButton:hover {{ background-color: {c.DANGER_HOVER}; }}
    QPushButton#GhostButton {{ background-color: transparent; border: 1px solid transparent; }}
    QPushButton#GhostButton:hover {{ background-color: {c.BG_TERTIARY}; }}
    QPushButton#PrimaryButton:disabled, QPushButton#DangerButton:disabled, QPushButton#SuccessButton:disabled {{
        background-color: {c.BG_SECONDARY};
        color: {c.TEXT_DISABLED};
        border: 1px solid {c.BORDER};
    }}
    QPushButton#GhostButton:disabled {{ color: {c.TEXT_DISABLED}; }}

    QToolButton {{
        background-color: transparent;
        border: 1px solid transparent;
        border-radius: {r.SM}px;
        padding: 4px 6px;
        color: {c.TEXT_PRIMARY};
    }}
    QToolButton:hover {{ background-color: {c.BG_TERTIARY}; }}
    QToolButton:pressed {{ background-color: {c.BG_PRESSED}; }}
    QToolButton:checked {{ background-color: {c.ACCENT_SOFT}; color: {c.ACCENT}; }}
    QToolButton::menu-indicator {{ image: url("{down}"); subcontrol-position: right center; width: 10px; }}

    /* ------------------------------------------------------------------ */
    /* Inputs                                                              */
    /* ------------------------------------------------------------------ */
    QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox, QComboBox, QDateEdit, QDateTimeEdit, QTimeEdit {{
        background-color: {c.BG_PRIMARY};
        color: {c.TEXT_PRIMARY};
        border: 1px solid {c.BORDER_STRONG};
        border-radius: {r.MD}px;
        padding: 5px 9px;
        selection-background-color: {c.ACCENT_SOFT};
        selection-color: {c.TEXT_PRIMARY};
    }}
    QLineEdit:hover, QSpinBox:hover, QDoubleSpinBox:hover, QComboBox:hover {{ border-color: {c.TEXT_TERTIARY}; }}
    QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {{
        border: 1px solid {c.ACCENT};
    }}
    QLineEdit:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled, QComboBox:disabled {{
        color: {c.TEXT_DISABLED};
        background-color: {c.BG_SECONDARY};
        border-color: {c.BORDER};
    }}
    QComboBox {{ padding-right: 26px; }}
    QComboBox::drop-down {{ border: none; width: 24px; subcontrol-position: center right; }}
    QComboBox::down-arrow {{ image: url("{down}"); width: 12px; height: 12px; }}
    QComboBox::down-arrow:disabled {{ image: url("{down_dis}"); }}
    QComboBox QAbstractItemView {{
        background-color: {c.BG_PRIMARY};
        border: 1px solid {c.BORDER_STRONG};
        border-radius: {r.MD}px;
        padding: 4px;
        selection-background-color: {c.BG_SELECTED};
        selection-color: {c.TEXT_PRIMARY};
        outline: none;
    }}
    QSpinBox, QDoubleSpinBox {{ padding-right: 22px; }}
    QSpinBox::up-button, QDoubleSpinBox::up-button, QSpinBox::down-button, QDoubleSpinBox::down-button,
    QDateEdit::up-button, QDateEdit::down-button {{
        subcontrol-origin: border;
        width: 20px;
        border: none;
        background: transparent;
    }}
    QSpinBox::up-button, QDoubleSpinBox::up-button, QDateEdit::up-button {{ subcontrol-position: top right; }}
    QSpinBox::down-button, QDoubleSpinBox::down-button, QDateEdit::down-button {{ subcontrol-position: bottom right; }}
    QSpinBox::up-button:hover, QDoubleSpinBox::up-button:hover, QSpinBox::down-button:hover, QDoubleSpinBox::down-button:hover {{
        background: {c.BG_TERTIARY};
    }}
    QSpinBox::up-arrow, QDoubleSpinBox::up-arrow, QDateEdit::up-arrow {{ image: url("{up}"); width: 10px; height: 10px; }}
    QSpinBox::down-arrow, QDoubleSpinBox::down-arrow, QDateEdit::down-arrow {{ image: url("{down}"); width: 10px; height: 10px; }}

    QCheckBox, QRadioButton {{ spacing: 8px; color: {c.TEXT_PRIMARY}; background: transparent; }}
    QCheckBox::indicator, QRadioButton::indicator {{
        width: 16px; height: 16px;
        border: 1px solid {c.BORDER_STRONG};
        background: {c.BG_PRIMARY};
    }}
    QCheckBox::indicator {{ border-radius: 4px; }}
    QRadioButton::indicator {{ border-radius: 9px; }}
    QCheckBox::indicator:hover, QRadioButton::indicator:hover {{ border-color: {c.ACCENT}; }}
    QCheckBox::indicator:checked {{ background: {c.ACCENT}; border-color: {c.ACCENT}; image: url("{check}"); }}
    QRadioButton::indicator:checked {{ background: {c.BG_PRIMARY}; border: 5px solid {c.ACCENT}; width: 8px; height: 8px; }}
    QCheckBox::indicator:disabled, QRadioButton::indicator:disabled {{ background: {c.BG_SECONDARY}; border-color: {c.BORDER}; }}

    /* ------------------------------------------------------------------ */
    /* Data grid                                                           */
    /* ------------------------------------------------------------------ */
    QTableWidget, QTableView, QTreeView, QTreeWidget {{
        background-color: {c.BG_PRIMARY};
        alternate-background-color: {c.BG_SECONDARY};
        gridline-color: {c.BORDER};
        color: {c.TEXT_PRIMARY};
        border: 1px solid {c.BORDER};
        border-radius: {r.MD}px;
        selection-background-color: {c.BG_SELECTED};
        selection-color: {c.TEXT_PRIMARY};
    }}
    QTableWidget::item, QTableView::item {{ padding: 4px 8px; border: none; }}
    QTableWidget::item:selected, QTableView::item:selected, QTreeView::item:selected {{
        background-color: {c.BG_SELECTED};
        color: {c.TEXT_PRIMARY};
    }}
    QTreeView::item {{ padding: 4px 2px; border-radius: {r.SM}px; }}
    QTreeView::item:hover {{ background-color: {c.BG_TERTIARY}; }}
    QHeaderView {{ background-color: {c.BG_SECONDARY}; border: none; }}
    QHeaderView::section {{
        background-color: {c.BG_SECONDARY};
        color: {c.TEXT_PRIMARY};
        padding: 7px 10px;
        border: none;
        border-right: 1px solid {c.BORDER};
        border-bottom: 1px solid {c.BORDER};
        font-weight: 600;
    }}
    QHeaderView::section:hover {{ background-color: {c.BG_TERTIARY}; }}
    QHeaderView::section:vertical {{ color: {c.TEXT_TERTIARY}; font-weight: 400; padding: 4px 8px; }}
    QTableCornerButton::section {{ background-color: {c.BG_SECONDARY}; border: none; border-bottom: 1px solid {c.BORDER}; }}

    /* ------------------------------------------------------------------ */
    /* Menus / Tooltips                                                    */
    /* ------------------------------------------------------------------ */
    QMenuBar {{ background-color: {c.BG_CHROME}; border-bottom: 1px solid {c.BORDER}; padding: 2px 4px; }}
    QMenuBar::item {{ background: transparent; padding: 5px 10px; border-radius: {r.SM}px; color: {c.TEXT_PRIMARY}; }}
    QMenuBar::item:selected {{ background-color: {c.BG_TERTIARY}; }}
    QMenu {{
        background-color: {c.BG_PRIMARY};
        border: 1px solid {c.BORDER_STRONG};
        border-radius: {r.LG}px;
        padding: 6px;
    }}
    QMenu::item {{
        padding: 7px 28px 7px 12px;
        border-radius: {r.SM}px;
        color: {c.TEXT_PRIMARY};
    }}
    QMenu::item:selected {{ background-color: {c.BG_SELECTED}; }}
    QMenu::item:disabled {{ color: {c.TEXT_DISABLED}; }}
    QMenu::separator {{ height: 1px; background: {c.BORDER}; margin: 5px 8px; }}
    QMenu::icon {{ padding-left: 8px; }}
    QToolTip {{
        background-color: {c.TEXT_PRIMARY};
        color: {c.BG_PRIMARY};
        border: none;
        border-radius: {r.SM}px;
        padding: 5px 9px;
    }}

    /* ------------------------------------------------------------------ */
    /* Tabs                                                                */
    /* ------------------------------------------------------------------ */
    QTabWidget::pane {{
        border: none;
        border-top: 1px solid {c.BORDER};
        background-color: {c.BG_PRIMARY};
        top: -1px;
    }}
    QTabBar {{ background: transparent; }}
    QTabBar::tab {{
        background: transparent;
        color: {c.TEXT_SECONDARY};
        padding: 8px 2px 9px 2px;
        margin-right: 18px;
        border: none;
        border-bottom: 2px solid transparent;
        font-weight: 500;
    }}
    QTabBar::tab:hover {{ color: {c.TEXT_PRIMARY}; }}
    QTabBar::tab:selected {{ color: {c.TEXT_PRIMARY}; border-bottom: 2px solid {c.ACCENT}; font-weight: 600; }}

    /* Group boxes read as flat, titled sections, not framed boxes. */
    QGroupBox {{
        border: none;
        border-top: 1px solid {c.BORDER};
        margin-top: 26px;
        padding: 14px 0 0 0;
        background: transparent;
        font-weight: 600;
    }}
    QGroupBox QWidget {{ font-weight: 400; }}
    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        left: 0px;
        top: 2px;
        padding: 0;
        color: {c.TEXT_PRIMARY};
        font-family: {t.FONT_DISPLAY};
        font-size: {t.SIZE_LG}px;
        font-weight: 600;
    }}
    QGroupBox::indicator {{ width: 16px; height: 16px; }}

    /* ------------------------------------------------------------------ */
    /* Lists                                                               */
    /* ------------------------------------------------------------------ */
    QListWidget, QListView {{
        background-color: {c.BG_PRIMARY};
        border: 1px solid {c.BORDER};
        border-radius: {r.MD}px;
        padding: 4px;
        outline: none;
    }}
    QListWidget::item, QListView::item {{
        padding: 7px 8px;
        border-radius: {r.SM}px;
        color: {c.TEXT_PRIMARY};
    }}
    QListWidget::item:hover, QListView::item:hover {{ background-color: {c.BG_TERTIARY}; }}
    QListWidget::item:selected, QListView::item:selected {{
        background-color: {c.BG_SELECTED};
        color: {c.TEXT_PRIMARY};
    }}

    /* ------------------------------------------------------------------ */
    /* Scroll bars: thin, no track                                         */
    /* ------------------------------------------------------------------ */
    QScrollBar:vertical {{ background: transparent; width: 10px; margin: 2px; }}
    QScrollBar:horizontal {{ background: transparent; height: 10px; margin: 2px; }}
    QScrollBar::handle:vertical {{ background: {c.BORDER_STRONG}; border-radius: 3px; min-height: 32px; margin: 0 2px; }}
    QScrollBar::handle:horizontal {{ background: {c.BORDER_STRONG}; border-radius: 3px; min-width: 32px; margin: 2px 0; }}
    QScrollBar::handle:hover {{ background: {c.TEXT_TERTIARY}; }}
    QScrollBar::add-line, QScrollBar::sub-line {{ height: 0px; width: 0px; }}
    QScrollBar::add-page, QScrollBar::sub-page {{ background: none; }}

    /* ------------------------------------------------------------------ */
    /* Chrome                                                              */
    /* ------------------------------------------------------------------ */
    QStatusBar {{
        background-color: {c.BG_CHROME};
        border-top: 1px solid {c.BORDER};
        color: {c.TEXT_SECONDARY};
        font-size: {t.SIZE_SM}px;
    }}
    QStatusBar::item {{ border: none; }}
    QSplitter::handle {{ background: {c.BORDER}; }}
    QSplitter::handle:horizontal {{ width: 1px; }}
    QSplitter::handle:vertical {{ height: 1px; }}
    QSplitter::handle:hover {{ background: {c.ACCENT}; }}
    QScrollArea {{ background-color: transparent; border: none; }}
    QScrollArea > QWidget > QWidget {{ background: transparent; }}
    QProgressBar {{
        background: {c.BG_TERTIARY}; border: none; border-radius: 3px; height: 6px; text-align: center; color: transparent;
    }}
    QProgressBar::chunk {{ background: {c.ACCENT}; border-radius: 3px; }}
    QSlider::groove:horizontal {{ height: 4px; background: {c.BG_TERTIARY}; border-radius: 2px; }}
    QSlider::handle:horizontal {{ width: 14px; height: 14px; margin: -5px 0; border-radius: 7px; background: {c.ACCENT}; }}

    /* ------------------------------------------------------------------ */
    /* Shared components (gui.components.modern_ui and the new shell)      */
    /* ------------------------------------------------------------------ */
    QFrame#Card {{
        background-color: {c.BG_PRIMARY};
        border: 1px solid {c.BORDER};
        border-radius: {r.LG}px;
    }}
    QFrame#Section {{
        background-color: {c.BG_SECONDARY};
        border: 1px solid {c.BORDER};
        border-radius: {r.MD}px;
    }}
    QLabel#HeadingLabel {{ color: {c.TEXT_PRIMARY}; font-family: {t.FONT_DISPLAY}; }}
    QLabel#TitleLabel {{
        color: {c.TEXT_PRIMARY};
        font-family: {t.FONT_DISPLAY};
        font-size: {t.SIZE_XXL + 2}px;
        font-weight: 650;
    }}
    QLabel#MutedLabel {{ color: {c.TEXT_SECONDARY}; }}
    QLabel#Chip {{
        color: {c.TEXT_SECONDARY}; border: 1px solid {c.BORDER}; border-radius: 10px; padding: 2px 9px;
        font-size: {t.SIZE_SM}px;
    }}
    QLabel#ChipAccent {{ color: {c.ACCENT}; background: {c.ACCENT_SOFT}; border-radius: 10px; padding: 3px 9px; font-size: {t.SIZE_SM}px; font-weight: 600; }}
    QLabel#ChipWarning {{ color: {c.WARNING}; background: {c.WARNING_SOFT}; border-radius: 10px; padding: 3px 9px; font-size: {t.SIZE_SM}px; font-weight: 600; }}
    QLabel#ChipSuccess {{ color: {c.SUCCESS}; background: {c.SUCCESS_SOFT}; border-radius: 10px; padding: 3px 9px; font-size: {t.SIZE_SM}px; font-weight: 600; }}

    /* Navigation rail (gui.components.sidebar) */
    QFrame#NavRail {{ background-color: {c.BG_CHROME}; border: none; border-right: 1px solid {c.BORDER}; }}
    QToolButton#NavRailButton {{
        border-radius: {r.LG - 2}px; padding: 6px 0px; color: {c.TEXT_SECONDARY};
        font-size: {t.SIZE_SM - 1}px; font-weight: 500;
    }}
    QToolButton#NavRailButton:hover {{ background-color: {c.BG_TERTIARY}; color: {c.TEXT_PRIMARY}; }}
    QToolButton#NavRailButton:checked {{ background-color: {c.ACCENT_SOFT}; color: {c.ACCENT}; font-weight: 600; }}

    /* Code editor */
    QPlainTextEdit#CodeEditor {{
        font-family: {t.FONT_MONO};
        font-size: {t.SIZE_LG}px;
        border-radius: {r.MD}px;
        padding: 6px 4px;
    }}
    """
