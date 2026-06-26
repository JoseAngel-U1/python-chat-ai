"""# !Paleta de colores y hojas de estilo (QSS) de la aplicación.

    #* Aquí vive TODO lo visual estático para que las clases de UI solo se
    #* preocupen por la estructura y la interacción.
"""

#! Paleta (tema oscuro con acento violeta):
COLORS: dict = {
    "bg":           "#0f1117",
    "surface":      "#1c1e26",
    "surface2":     "#252836",
    "border":       "#2e3141",
    "accent":       "#6c63ff",
    "accent_hover": "#7b74ff",
    "accent_dim":   "#3d3870",
    "text":         "#e2e4f0",
    "text_muted":   "#6b7080",
    "text_code":    "#f0c97a",
    "user_name":    "#7dd3fc",
    "ai_name":      "#c4b5fd",
    "success":      "#4ade80",
    "warning":      "#fbbf24",
    "error":        "#f87171",
}

#! QSS global de la ventana principal:
GLOBAL_QSS: str = f"""
    QMainWindow, QWidget#central {{
        background: {COLORS['bg']};
    }}
    QScrollArea  {{ border: none; background: {COLORS['bg']}; }}
    QScrollBar:vertical {{
        background: {COLORS['bg']};
        width: 8px;
        border-radius: 4px;
    }}
    QScrollBar::handle:vertical {{
        background: {COLORS['border']};
        border-radius: 4px;
        min-height: 30px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: {COLORS['accent']};
    }}
    QScrollBar::add-line:vertical,
    QScrollBar::sub-line:vertical {{ height: 0; }}
    QFrame#bubble {{
        background: {COLORS['surface']};
        border-radius: 0px;
    }}
"""

#! QSS de los campos del header: 
HEADER_FRAME_QSS: str = f"background: {COLORS['surface']};"
SEPARATOR_QSS: str  = f"background: {COLORS['border']};"
LOGO_TEXT_QSS: str  = (
    f"color: {COLORS['text']}; font-size: 14pt; font-weight: 700;"
)
LOGO_ICON_QSS: str  = (
    f"color: {COLORS['accent']}; font-size: 16pt; font-weight: 700;"
)
STATUS_LBL_QSS: str = "font-size: 9pt;"   #? el color se setea dinámicamente

#! Botones del header:
PRIMARY_BTN_QSS: str = f"""
    QPushButton {{
        background: {COLORS['accent']}; color: #fff;
        border: none; border-radius: 5px;
        padding: 6px 14px; font-size: 9pt; font-weight: 700;
    }}
    QPushButton:hover {{ background: {COLORS['accent_hover']}; }}
"""

GHOST_BTN_QSS: str = f"""
    QPushButton {{
        background: transparent; color: {COLORS['text_muted']};
        border: none; border-radius: 5px;
        padding: 6px 12px; font-size: 9pt;
    }}
    QPushButton:hover {{
        background: {COLORS['surface2']};
        color: {COLORS['text']};
    }}
"""

#! Área de input: 
INPUT_AREA_QSS: str    = f"background: {COLORS['surface']};"
INPUT_FIELD_QSS: str   = f"""
    QTextEdit {{
        background: {COLORS['surface2']};
        color: {COLORS['text']};
        border: 1px solid {COLORS['border']};
        border-radius: 6px;
        padding: 10px 14px;
        font-size: 11pt;
    }}
    QTextEdit:focus {{
        border-color: {COLORS['accent']};
    }}
"""
SEND_BUTTON_QSS: str   = f"""
    QPushButton {{
        background: {COLORS['accent']};
        color: #ffffff;
        border: none;
        border-radius: 6px;
        font-size: 10pt;
        font-weight: 700;
    }}
    QPushButton:hover   {{ background: {COLORS['accent_hover']}; }}
    QPushButton:disabled {{ background: {COLORS['accent_dim']}; color: #888; }}
"""
INPUT_HINT_QSS: str    = (
    f"color: {COLORS['text_muted']}; font-size: 8pt; background: transparent;"
)

#! Burbuja de mensaje :
CHAT_WIDGET_QSS: str   = f"background: {COLORS['bg']};"

BUBBLE_NAME_QSS: str   = "font-weight: 700; font-size: 10pt;"   #? color dinámico
BUBBLE_TS_QSS: str     = f"color: {COLORS['text_muted']}; font-size: 8pt;"
BUBBLE_TEXT_QSS: str   = (
    f"color: {COLORS['text']}; font-size: 11pt;"
    f" padding-left: 20px; line-height: 150%;"
)
CODE_FRAME_QSS: str    = (
    f"background: {COLORS['surface2']};"
    f" border-radius: 6px;"
    f" border: 1px solid {COLORS['border']};"
)
CODE_LANG_QSS: str     = (
    f"color: {COLORS['text_muted']}; font-size: 8pt;"
    f" font-family: Consolas, monospace;"
)
CODE_BODY_QSS: str     = (
    f"color: {COLORS['text_code']}; font-size: 10pt;"
    f" font-family: Consolas, monospace;"
)

#! Diálogo de Configuración:
SETTINGS_DIALOG_QSS: str = f"""
    QDialog   {{ background: {COLORS['bg']}; }}
    QLabel    {{ color: {COLORS['text_muted']}; font-size: 10pt; }}
    QLineEdit, QTextEdit {{
        background: {COLORS['surface2']};
        color: {COLORS['text']};
        border: 1px solid {COLORS['border']};
        border-radius: 5px;
        padding: 7px 10px;
        font-size: 10pt;
    }}
    QLineEdit:focus, QTextEdit:focus {{
        border-color: {COLORS['accent']};
    }}
    QPushButton {{
        background: {COLORS['surface2']};
        color: {COLORS['text']};
        border: none;
        border-radius: 5px;
        padding: 8px 20px;
        font-size: 10pt;
    }}
    QPushButton:hover {{ background: {COLORS['border']}; }}
    QPushButton#save {{
        background: {COLORS['accent']};
        color: #fff;
        font-weight: 700;
    }}
    QPushButton#save:hover {{ background: {COLORS['accent_hover']}; }}
"""
SETTINGS_HEADER_QSS: str = f"background: {COLORS['surface']};"
SETTINGS_TITLE_QSS: str  = (
    f"color: {COLORS['text']}; font-size: 13pt; font-weight: 700;"
)
SETTINGS_FOOTER_QSS: str = f"background: {COLORS['surface']};"