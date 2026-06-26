"""#! Burbuja individual de mensaje (usuario o asistente).

    #* Renderiza el nombre del emisor con su timestamp y el contenido.
    #* Los bloques de código entre ``` se muestran con fondo y color distintos.
"""
from __future__ import annotations

from datetime import datetime

from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout
from PySide6.QtCore import Qt

from .styles import (
    COLORS,
    BUBBLE_NAME_QSS,
    BUBBLE_TEXT_QSS,
    BUBBLE_TS_QSS,
    CODE_BODY_QSS,
    CODE_FRAME_QSS,
    CODE_LANG_QSS,
    SEPARATOR_QSS,
)


class MessageBubble(QFrame):
    #TODO: Muestra un único mensaje con nombre del emisor, timestamp y contenido.

    def __init__(self, sender: str, text: str, parent=None):
        super().__init__(parent)
        self.setObjectName("bubble")
        self._setup(sender, text)

    def _setup(self, sender: str, text: str):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 2)
        layout.setSpacing(4)

        #* Cabecera: nombre + timestamp 
        header = QHBoxLayout()
        header.setSpacing(10)

        name_color = COLORS["user_name"] if sender == "user" else COLORS["ai_name"]
        icon       = "👤" if sender == "user" else "◈"
        name_text  = "Tú" if sender == "user" else "Asistente"
        ts         = datetime.now().strftime("%H:%M")

        name_lbl = QLabel(f"{icon}  {name_text}")
        name_lbl.setStyleSheet(f"color: {name_color}; {BUBBLE_NAME_QSS}")

        ts_lbl = QLabel(ts)
        ts_lbl.setStyleSheet(BUBBLE_TS_QSS)

        header.addWidget(name_lbl)
        header.addWidget(ts_lbl)
        header.addStretch()
        layout.addLayout(header)

        #* Contenido: texto con soporte básico de bloques ```
        self._render_content(layout, text)

        #* Separador sutil al final
        line = QFrame()
        line.setFixedHeight(1)
        line.setStyleSheet(SEPARATOR_QSS)
        layout.addWidget(line)

    def _render_content(self, layout: QVBoxLayout, text: str):
        #* Divide el texto en segmentos normales y bloques de código.
        segments = text.split("```")
        for i, seg in enumerate(segments):
            if not seg.strip():
                continue
            if i % 2 == 0:
                #** Texto normal — QLabel con word-wrap
                lbl = QLabel(seg.strip())
                lbl.setWordWrap(True)
                lbl.setTextInteractionFlags(
                    Qt.TextInteractionFlag.TextSelectableByMouse)
                lbl.setStyleSheet(BUBBLE_TEXT_QSS)
                layout.addWidget(lbl)
            else:
                #** Bloque de código
                lines = seg.split("\n", 1)
                lang_hint = lines[0].strip()
                code_body = lines[1].strip() if len(lines) > 1 else lines[0].strip()

                code_frame = QFrame()
                code_frame.setStyleSheet(CODE_FRAME_QSS)
                cf_lay = QVBoxLayout(code_frame)
                cf_lay.setContentsMargins(14, 10, 14, 10)

                if lang_hint:
                    lang_lbl = QLabel(lang_hint)
                    lang_lbl.setStyleSheet(CODE_LANG_QSS)
                    cf_lay.addWidget(lang_lbl)

                code_lbl = QLabel(code_body)
                code_lbl.setWordWrap(True)
                code_lbl.setTextInteractionFlags(
                    Qt.TextInteractionFlag.TextSelectableByMouse)
                code_lbl.setStyleSheet(CODE_BODY_QSS)
                cf_lay.addWidget(code_lbl)

                layout.addWidget(code_frame)