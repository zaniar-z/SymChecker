import sys
import os
import json
import csv

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QMessageBox, QTableWidget,
    QTableWidgetItem, QHeaderView, QGroupBox, QComboBox, QSpinBox,
    QLineEdit, QTextEdit, QStatusBar, QFrame, QSizePolicy
)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize
from PySide6.QtGui import QFont, QColor, QPalette, QIcon

# ---------------------------------------------------------------------------
# Theme definitions
# ---------------------------------------------------------------------------
THEMES = {
    "dark": {
        "bg_primary":      "#1a1d23",
        "bg_secondary":    "#22262f",
        "bg_card":         "#2a2f3a",
        "bg_input":        "#1e222a",
        "accent":          "#5c8aff",
        "accent_hover":    "#7aa3ff",
        "accent_subtle":   "#2a3554",
        "text_primary":    "#e8eaf0",
        "text_secondary":  "#8890a4",
        "border":          "#363c4a",
        "border_focus":    "#5c8aff",
        "success":         "#3ecf8e",
        "warning":         "#f5a623",
        "error":           "#f25f5c",
        "row_alt":         "#252a34",
        "row_hover":       "#2f3547",
        "header_bg":       "#1e222a",
        "scrollbar":       "#363c4a",
        "scrollbar_hover": "#5c8aff",
    },
    "light": {
        "bg_primary":      "#f0f2f7",
        "bg_secondary":    "#ffffff",
        "bg_card":         "#ffffff",
        "bg_input":        "#f5f7fb",
        "accent":          "#3b6ef0",
        "accent_hover":    "#2554d4",
        "accent_subtle":   "#dde6ff",
        "text_primary":    "#1a1d23",
        "text_secondary":  "#6b7280",
        "border":          "#dde1ea",
        "border_focus":    "#3b6ef0",
        "success":         "#0f9b6b",
        "warning":         "#c87b00",
        "error":           "#d63c39",
        "row_alt":         "#f8f9fc",
        "row_hover":       "#eef2ff",
        "header_bg":       "#f0f2f7",
        "scrollbar":       "#dde1ea",
        "scrollbar_hover": "#3b6ef0",
    }
}

def build_stylesheet(t: dict) -> str:
    return f"""
/* ── Base ── */
QWidget {{
    background-color: {t['bg_primary']};
    color: {t['text_primary']};
    font-family: "Vazirmatn", "Vazir", "Segoe UI", "SF Pro Display", sans-serif;
    font-size: 10pt;
    selection-background-color: {t['accent']};
    selection-color: #ffffff;
}}

/* ── Main window ── */
QMainWindow {{
    background-color: {t['bg_primary']};
}}

/* ── Cards / group boxes ── */
QGroupBox {{
    background-color: {t['bg_card']};
    border: 1px solid {t['border']};
    border-radius: 10px;
    margin-top: 14px;
    padding: 12px 10px 10px 10px;
    font-weight: 600;
    color: {t['text_secondary']};
    font-size: 9pt;
    letter-spacing: 0.5px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 10px;
    left: 14px;
    color: {t['text_secondary']};
}}

/* ── Inputs ── */
QLineEdit, QTextEdit {{
    background-color: {t['bg_card']};
    border: 1.5px solid {t['border']};
    border-radius: 7px;
    padding: 7px 10px;
    color: {t['text_primary']};
}}
QLineEdit:focus, QTextEdit:focus {{
    border-color: {t['border_focus']};
}}
QLineEdit::placeholder {{
    color: {t['text_secondary']};
}}

/* ── ComboBox ── */
QComboBox {{
    background-color: {t['bg_card']};
    border: 1.5px solid {t['border']};
    border-radius: 7px;
    padding: 6px 24px 6px 10px;
    color: {t['text_primary']};
}}
QComboBox#iconBtn {{
    background-color: transparent;
    border: 1.5px solid {t['border']};
    color: {t['text_secondary']};
    font-size: 9pt;
    font-weight: 600;
    padding: 6px 22px 6px 10px;
}}
QComboBox#iconBtn:hover {{
    background-color: {t['bg_card']};
    color: {t['text_primary']};
    border-color: {t['accent']};
}}
QComboBox:focus {{
    border-color: {t['border_focus']};
}}
QComboBox::drop-down {{
    subcontrol-origin: padding;
    subcontrol-position: center right;
    border: none;
    width: 20px;
    background: transparent;
}}
QComboBox::down-arrow {{
    width: 0;
    height: 0;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid {t['text_secondary']};
}}
QComboBox QAbstractItemView {{
    background-color: {t['bg_card']};
    border: 1px solid {t['border']};
    border-radius: 7px;
    color: {t['text_primary']};
    selection-background-color: {t['accent_subtle']};
    selection-color: {t['accent']};
    padding: 4px;
    outline: none;
}}

/* ── SpinBox ── */
QSpinBox {{
    background-color: {t['bg_card']};
    border: 1.5px solid {t['border']};
    border-radius: 7px;
    padding: 6px 8px;
    color: {t['text_primary']};
    min-width: 60px;
}}
QSpinBox:focus {{
    border-color: {t['border_focus']};
}}
QSpinBox::up-button, QSpinBox::down-button {{
    background-color: transparent;
    border: none;
    width: 16px;
}}

/* ── Buttons ── */
QPushButton {{
    background-color: {t['accent']};
    color: #ffffff;
    border: none;
    padding: 8px 18px;
    border-radius: 7px;
    font-weight: 700;
    font-size: 9.5pt;
    letter-spacing: 0.3px;
}}
QPushButton:hover {{
    background-color: {t['accent_hover']};
}}
QPushButton:pressed {{
    background-color: {t['accent']};
    padding: 9px 17px 7px 19px;
}}
QPushButton#secondaryBtn {{
    background-color: transparent;
    color: {t['accent']};
    border: 1.5px solid {t['accent']};
}}
QPushButton#secondaryBtn:hover {{
    background-color: {t['accent_subtle']};
}}
QPushButton#iconBtn {{
    background-color: transparent;
    color: {t['text_secondary']};
    border: 1.5px solid {t['border']};
    padding: 6px 12px;
    font-size: 9pt;
    font-weight: 600;
}}
QPushButton#iconBtn:hover {{
    background-color: {t['bg_card']};
    color: {t['text_primary']};
    border-color: {t['accent']};
}}
QPushButton#iconBtn:checked {{
    background-color: {t['accent_subtle']};
    color: {t['accent']};
    border-color: {t['accent']};
}}

/* ── Table ── */
QTableWidget {{
    background-color: {t['bg_card']};
    border: 1px solid {t['border']};
    border-radius: 10px;
    gridline-color: {t['border']};
    alternate-background-color: {t['row_alt']};
    outline: none;
}}
QTableWidget::item {{
    padding: 6px 10px;
    border: none;
}}
QTableWidget::item:selected {{
    background-color: {t['accent_subtle']};
    color: {t['accent']};
}}
QTableWidget::item:hover {{
    background-color: {t['row_hover']};
}}
QHeaderView {{
    background-color: transparent;
}}
QHeaderView::section {{
    background-color: {t['header_bg']};
    color: {t['text_secondary']};
    padding: 8px 10px;
    border: none;
    border-bottom: 2px solid {t['accent']};
    font-weight: 700;
    font-size: 9pt;
    letter-spacing: 0.5px;
}}
QHeaderView::section:first {{
    border-top-left-radius: 10px;
}}
QHeaderView::section:last {{
    border-top-right-radius: 10px;
}}

/* ── Scrollbars ── */
QScrollBar:vertical {{
    background: transparent;
    width: 7px;
    margin: 0;
}}
QScrollBar::handle:vertical {{
    background: {t['scrollbar']};
    border-radius: 3px;
    min-height: 30px;
}}
QScrollBar::handle:vertical:hover {{
    background: {t['scrollbar_hover']};
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0;
}}

/* ── Status bar ── */
QStatusBar {{
    background-color: {t['bg_secondary']};
    color: {t['text_secondary']};
    border-top: 1px solid {t['border']};
    font-size: 8.5pt;
    padding: 2px 10px;
}}

/* ── Separator ── */
QFrame[frameShape="4"], QFrame[frameShape="5"] {{
    color: {t['border']};
}}

/* ── Labels ── */
QLabel#appTitle {{
    font-size: 22pt;
    font-weight: 800;
    color: {t['accent']};
    letter-spacing: -0.5px;
}}
QLabel#appSubtitle {{
    font-size: 10pt;
    color: {t['text_secondary']};
    font-weight: 400;
}}
QLabel#badgeLabel {{
    background-color: {t['accent_subtle']};
    color: {t['accent']};
    border-radius: 5px;
    padding: 2px 8px;
    font-size: 8.5pt;
    font-weight: 700;
}}
"""


# ---------------------------------------------------------------------------
# i18n engine
# ---------------------------------------------------------------------------
class I18n:
    def __init__(self, locales_dir: str):
        self.locales_dir = locales_dir
        self.data: dict = {}
        self.lang = "fa"

    def load(self, lang: str):
        path = os.path.join(self.locales_dir, f"{lang}.json")
        with open(path, "r", encoding="utf-8") as f:
            self.data = json.load(f)
        self.lang = lang

    def t(self, key: str, **kwargs) -> str:
        text = self.data.get(key, key)
        for k, v in kwargs.items():
            text = text.replace(f"{{{k}}}", str(v))
        return text

    def available(self) -> list[str]:
        files = []
        if os.path.isdir(self.locales_dir):
            for f in os.listdir(self.locales_dir):
                if f.endswith(".json"):
                    files.append(f[:-5])
        return sorted(files)

# ---------------------------------------------------------------------------
# Main application
# ---------------------------------------------------------------------------
class SymCheck(QMainWindow):
    PAIRS = {
        '""': ('"', '"'),
        "''": ("'", "'"),
        '()': ('(', ')'),
        '[]': ('[', ']'),
        '{}': ('{', '}'),
    }

    def __init__(self):
        super().__init__()
        self.file_lines: list[str] = []
        self.results: list[tuple] = []
        self.current_theme = "dark"

        # locate locales folder next to this script
        base = os.path.dirname(os.path.abspath(__file__))
        self.i18n = I18n(os.path.join(base, "locales"))
        self.i18n.load("en")

        self.setWindowTitle("SymCheck")
        self.setMinimumSize(860, 680)
        self.setAcceptDrops(True)

        self._build_ui()
        self._apply_theme(self.current_theme)
        self._retranslate()

    # ------------------------------------------------------------------ UI build
    def _build_ui(self):
        root = QWidget()
        self.setCentralWidget(root)
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(18, 14, 18, 10)
        root_layout.setSpacing(12)

        # ── Header row ──────────────────────────────────────────────────────
        header = QHBoxLayout()
        header.setSpacing(0)

        title_col = QVBoxLayout()
        title_col.setSpacing(2)
        self.lbl_title = QLabel("SymCheck")
        self.lbl_title.setObjectName("appTitle")
        self.lbl_subtitle = QLabel()
        self.lbl_subtitle.setObjectName("appSubtitle")
        title_col.addWidget(self.lbl_title)
        title_col.addWidget(self.lbl_subtitle)
        header.addLayout(title_col)
        header.addStretch()

        # Language switcher — QComboBox
        self.lang_combo = QComboBox()
        self.lang_combo.setObjectName("iconBtn")
        self.lang_combo.setFixedWidth(80)
        for lang in self.i18n.available():
            self.lang_combo.addItem(lang.upper(), lang)
        self.lang_combo.currentIndexChanged.connect(self._on_lang_changed)
        self.lang_combo.blockSignals(True)
        self.lang_combo.setCurrentIndex(self.i18n.available().index("en"))
        self.lang_combo.blockSignals(False)
        header.addWidget(self.lang_combo)
        header.addSpacing(8)

        # Theme toggle
        self.btn_theme = QPushButton()
        self.btn_theme.setObjectName("iconBtn")
        self.btn_theme.setCheckable(True)
        self.btn_theme.setFixedWidth(90)
        self.btn_theme.clicked.connect(self._toggle_theme)
        header.addWidget(self.btn_theme)

        root_layout.addLayout(header)

        # ── Thin divider ────────────────────────────────────────────────────
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        root_layout.addWidget(sep)

        # ── Settings card ───────────────────────────────────────────────────
        self.group_settings = QGroupBox()
        settings_v = QVBoxLayout(self.group_settings)
        settings_v.setSpacing(10)

        # File row
        file_row = QHBoxLayout()
        self.file_edit = QLineEdit()
        self.file_edit.setMinimumHeight(36)
        file_row.addWidget(self.file_edit)
        self.btn_browse = QPushButton()
        self.btn_browse.setMinimumHeight(36)
        self.btn_browse.clicked.connect(self._browse_file)
        file_row.addWidget(self.btn_browse)
        settings_v.addLayout(file_row)

        # Options row — single HBox, no wrapping, compact fixed widths
        opts_row = QHBoxLayout()
        opts_row.setSpacing(8)
        opts_row.setContentsMargins(0, 0, 0, 0)

        self.lbl_pair = QLabel()
        self.lbl_pair.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        opts_row.addWidget(self.lbl_pair)

        self.pair_combo = QComboBox()
        self.pair_combo.addItems(self.PAIRS.keys())
        self.pair_combo.setFixedWidth(110)
        opts_row.addWidget(self.pair_combo)

        opts_row.addSpacing(16)

        self.lbl_cond = QLabel()
        self.lbl_cond.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        opts_row.addWidget(self.lbl_cond)

        self.cond_combo = QComboBox()
        self.cond_combo.setMinimumWidth(140)
        self.cond_combo.setMaximumWidth(180)
        opts_row.addWidget(self.cond_combo)

        opts_row.addSpacing(16)

        self.lbl_count = QLabel()
        self.lbl_count.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        opts_row.addWidget(self.lbl_count)

        self.count_spin = QSpinBox()
        self.count_spin.setRange(1, 100)
        self.count_spin.setValue(3)
        self.count_spin.setFixedWidth(68)
        opts_row.addWidget(self.count_spin)

        opts_row.addStretch()
        settings_v.addLayout(opts_row)
        root_layout.addWidget(self.group_settings)

        # ── Action buttons ───────────────────────────────────────────────────
        action_row = QHBoxLayout()
        self.btn_analyze = QPushButton()
        self.btn_analyze.setMinimumHeight(40)
        self.btn_analyze.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_analyze.clicked.connect(self._analyze_file)
        action_row.addWidget(self.btn_analyze)

        self.btn_export = QPushButton()
        self.btn_export.setObjectName("secondaryBtn")
        self.btn_export.setMinimumHeight(40)
        self.btn_export.setFixedWidth(150)
        self.btn_export.clicked.connect(self._export_csv)
        action_row.addWidget(self.btn_export)
        root_layout.addLayout(action_row)

        # ── Results table ────────────────────────────────────────────────────
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setHighlightSections(False)
        self.table.itemClicked.connect(self._show_preview)
        root_layout.addWidget(self.table)

        # ── Preview card ─────────────────────────────────────────────────────
        self.group_preview = QGroupBox()
        prev_v = QVBoxLayout(self.group_preview)
        self.preview_edit = QTextEdit()
        self.preview_edit.setReadOnly(True)
        self.preview_edit.setFixedHeight(72)
        prev_v.addWidget(self.preview_edit)
        root_layout.addWidget(self.group_preview)

        # ── Status bar ───────────────────────────────────────────────────────
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

    # ---------------------------------------------------------------- i18n
    def _retranslate(self):
        t = self.i18n.t
        # RTL / LTR layout direction
        if self.i18n.lang == "fa":
            QApplication.instance().setLayoutDirection(Qt.RightToLeft)
        else:
            QApplication.instance().setLayoutDirection(Qt.LeftToRight)

        self.lbl_subtitle.setText(t("app_subtitle"))
        self.group_settings.setTitle(t("group_settings"))
        self.file_edit.setPlaceholderText(t("file_placeholder"))
        self.btn_browse.setText(t("btn_browse"))
        self.lbl_pair.setText(t("label_pair"))
        self.lbl_cond.setText(t("label_condition"))
        self.lbl_count.setText(t("label_count"))

        # repopulate condition combo keeping selection
        prev = self.cond_combo.currentIndex()
        self.cond_combo.blockSignals(True)
        self.cond_combo.clear()
        self.cond_combo.addItem(t("cond_gte"), "gte")
        self.cond_combo.addItem(t("cond_lt"), "lt")
        self.cond_combo.setCurrentIndex(max(prev, 0))
        self.cond_combo.blockSignals(False)

        self.btn_analyze.setText(t("btn_analyze"))
        self.btn_export.setText(t("btn_export"))

        self.table.setHorizontalHeaderLabels([
            t("col_error_type"),
            t("col_line_num"),
            t("col_line_content"),
        ])

        self.group_preview.setTitle(t("group_preview"))

        # theme button label
        if self.current_theme == "dark":
            self.btn_theme.setText(t("theme_light"))
        else:
            self.btn_theme.setText(t("theme_dark"))

        self.status_bar.showMessage(t("status_ready"))

    def _set_lang(self, lang: str):
        self.i18n.load(lang)
        self._retranslate()

    def _on_lang_changed(self, idx: int):
        lang = self.lang_combo.itemData(idx)
        self.i18n.load(lang)
        self._retranslate()

    # ---------------------------------------------------------------- theme
    def _apply_theme(self, name: str):
        self.current_theme = name
        self.setStyleSheet(build_stylesheet(THEMES[name]))

    def _toggle_theme(self):
        new = "light" if self.current_theme == "dark" else "dark"
        self._apply_theme(new)
        t = self.i18n.t
        self.btn_theme.setText(t("theme_light") if new == "dark" else t("theme_dark"))

    # ---------------------------------------------------------------- file IO
    def _browse_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Open File", "",
            "Text Files (*.txt *.py *.json *.md *.srt);;All Files (*.*)"
        )
        if path:
            self.file_edit.setText(path)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        url = event.mimeData().urls()[0]
        if url.isLocalFile():
            self.file_edit.setText(url.toLocalFile())
            self._analyze_file()

    # ---------------------------------------------------------------- analysis
    def _analyze_file(self):
        t = self.i18n.t
        file_path = self.file_edit.text().strip()
        if not file_path:
            QMessageBox.warning(self, t("err_title"), t("err_no_file"))
            return

        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                self.file_lines = f.readlines()
        except Exception as e:
            QMessageBox.critical(self, t("err_read_file"), str(e))
            return

        self.status_bar.showMessage(t("status_analyzing"))
        self.table.setRowCount(0)
        self.preview_edit.clear()

        pair_key = self.pair_combo.currentText()
        start_c, end_c = self.PAIRS[pair_key]
        target = self.count_spin.value()
        cond = self.cond_combo.currentData()  # "gte" or "lt"

        self.results = []
        for i, line in enumerate(self.file_lines):
            content = line.strip()
            c_start = line.count(start_c)
            c_end = line.count(end_c)

            if c_start != c_end:
                self.results.append((t("err_type_mismatch"), i + 1, content))

            total = c_start + c_end if start_c != end_c else c_start

            if cond == "gte" and total >= target:
                self.results.append((t("err_type_high", n=total), i + 1, content))
            elif cond == "lt" and 0 < total < target:
                self.results.append((t("err_type_low", n=total), i + 1, content))

        self._populate_table()
        count = len(self.results)
        self.status_bar.showMessage(t("status_done", count=count))

        if not self.results:
            QMessageBox.information(self, t("info_title"), t("info_no_result"))

    def _populate_table(self):
        self.table.setRowCount(len(self.results))
        accent = THEMES[self.current_theme]["accent"]
        error_col = THEMES[self.current_theme]["error"]
        warning_col = THEMES[self.current_theme]["warning"]

        for row, (err_type, line_num, content) in enumerate(self.results):
            item_type = QTableWidgetItem(err_type)
            # colour-code by type
            if "mismatch" in err_type.lower() or "تطابق" in err_type:
                item_type.setForeground(QColor(error_col))
            elif "high" in err_type.lower() or "بالا" in err_type:
                item_type.setForeground(QColor(warning_col))
            else:
                item_type.setForeground(QColor(accent))

            item_num = QTableWidgetItem()
            item_num.setData(Qt.DisplayRole, line_num)
            item_num.setTextAlignment(Qt.AlignCenter)

            self.table.setItem(row, 0, item_type)
            self.table.setItem(row, 1, item_num)
            self.table.setItem(row, 2, QTableWidgetItem(content))

        self.table.resizeRowsToContents()

    def _show_preview(self, item):
        row = item.row()
        num_item = self.table.item(row, 1)
        if num_item:
            line_idx = int(num_item.text()) - 1
            if 0 <= line_idx < len(self.file_lines):
                self.preview_edit.setText(self.file_lines[line_idx].strip())

    # ---------------------------------------------------------------- export
    def _export_csv(self):
        t = self.i18n.t
        if not self.results:
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "Export CSV", "symcheck_results.csv", t("export_filter")
        )
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow([
                t("col_error_type"), t("col_line_num"), t("col_line_content")
            ])
            writer.writerows(self.results)
        self.status_bar.showMessage(t("export_success"))


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = SymCheck()
    window.show()
    sys.exit(app.exec())
