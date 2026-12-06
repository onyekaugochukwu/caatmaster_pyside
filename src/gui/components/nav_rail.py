"""
Navigation rail: the narrow icon column on the far left of the main window.

One place for moving between the app's main areas (Home, Data, Transform,
SQL, Charts, Reports, Projects, AI, Settings), so the sidebar next to it can
hold datasets and tools only. Styling comes from QFrame#NavRail and
QToolButton#NavRailButton in theme.py.
"""
from typing import Dict

import qtawesome as qta
from PySide6.QtCore import Qt, QSize, Signal
from PySide6.QtWidgets import QButtonGroup, QFrame, QToolButton, QVBoxLayout

from gui.theme import Colors

# (key, label, icon, tooltip). Keys are the main window's view names, except
# "ai" (toggles the AI panel) and "search" (opens the command palette).
NAV_ITEMS = [
    ("dashboard", "Home", "fa5s.home", "Project home"),
    ("data", "Data", "fa5s.table", "Data: import and browse datasets"),
    ("transform", "Transform", "fa5s.sliders-h", "Transform: applied steps and operations"),
    ("sql", "SQL", "fa5s.code", "SQL editor (DuckDB)"),
    ("visualizations", "Charts", "fa5s.chart-bar", "Charts"),
    ("reports", "Reports", "fa5s.file-alt", "Reports"),
    ("projects", "Projects", "fa5s.folder", "Projects"),
]
BOTTOM_ITEMS = [
    ("ai", "AI", "fa5s.magic", "AI assistant"),
    ("settings", "Settings", "fa5s.cog", "Settings"),
]


class NavRail(QFrame):
    navigation_requested = Signal(str)   # view name
    ai_toggled = Signal()
    search_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("NavRail")
        self.setFixedWidth(68)
        self._buttons: Dict[str, QToolButton] = {}
        self._group = QButtonGroup(self)
        self._group.setExclusive(True)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 10, 6, 10)
        layout.setSpacing(2)

        search = self._make_button("search", "Search", "fa5s.search", "Search or run a command (Ctrl+K)", checkable=False)
        search.clicked.connect(self.search_requested.emit)
        layout.addWidget(search)
        layout.addSpacing(6)

        for key, label, icon, tip in NAV_ITEMS:
            btn = self._make_button(key, label, icon, tip)
            btn.clicked.connect(lambda _=False, k=key: self.navigation_requested.emit(k))
            self._group.addButton(btn)
            layout.addWidget(btn)

        layout.addStretch(1)
        for key, label, icon, tip in BOTTOM_ITEMS:
            btn = self._make_button(key, label, icon, tip, checkable=(key != "ai"))
            if key == "ai":
                btn.clicked.connect(self.ai_toggled.emit)
            else:
                btn.clicked.connect(lambda _=False, k=key: self.navigation_requested.emit(k))
                self._group.addButton(btn)
            layout.addWidget(btn)

    def _make_button(self, key: str, label: str, icon: str, tip: str, checkable: bool = True) -> QToolButton:
        btn = QToolButton(self)
        btn.setObjectName("NavRailButton")
        btn.setText(label)
        btn.setToolTip(tip)
        btn.setAccessibleName(label)
        btn.setIcon(qta.icon(icon, color=Colors.TEXT_SECONDARY, color_on=Colors.ACCENT,
                             color_active=Colors.TEXT_PRIMARY))
        btn.setIconSize(QSize(18, 18))
        btn.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
        btn.setCheckable(checkable)
        btn.setFixedSize(56, 52)
        btn.setCursor(Qt.PointingHandCursor)
        self._buttons[key] = btn
        return btn

    def set_active(self, view_name: str):
        """Highlight the item for the current view (without emitting)."""
        btn = self._buttons.get(view_name)
        if btn is not None and btn.isCheckable():
            btn.setChecked(True)
