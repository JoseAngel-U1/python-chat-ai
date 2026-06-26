"""#! Diálogo modal de Configuración (API key, URL, modelo, system prompt)."""
from __future__ import annotations

from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from PySide6.QtCore import Qt

from backend.models import ChatConfig

from .styles import (
    SETTINGS_DIALOG_QSS,
    SETTINGS_FOOTER_QSS,
    SETTINGS_HEADER_QSS,
    SETTINGS_TITLE_QSS,
    SEPARATOR_QSS,
)


class SettingsDialog(QDialog):
    #TODO: Modal con los campos de configuración de la API.

    def __init__(self, config: ChatConfig, parent=None):
        super().__init__(parent)
        self.config = ChatConfig(
            api_key=config.api_key,
            api_url=config.api_url,
            model=config.model,
            system_prompt=config.system_prompt,
        )
        self.setWindowTitle("Configuración")
        self.setFixedSize(600, 420)
        self._build()

    def _build(self):
        self.setStyleSheet(SETTINGS_DIALOG_QSS)

        root_lay = QVBoxLayout(self)
        root_lay.setContentsMargins(0, 0, 0, 0)
        root_lay.setSpacing(0)

        #* Header del modal
        hdr = QFrame()
        hdr.setFixedHeight(54)
        hdr.setStyleSheet(SETTINGS_HEADER_QSS)
        hdr_lay = QHBoxLayout(hdr)
        hdr_lay.setContentsMargins(24, 0, 24, 0)
        title = QLabel("⚙   Configuración de API")
        title.setStyleSheet(SETTINGS_TITLE_QSS)
        hdr_lay.addWidget(title)
        root_lay.addWidget(hdr)

        sep = QFrame()
        sep.setFixedHeight(1)
        sep.setStyleSheet(SEPARATOR_QSS)
        root_lay.addWidget(sep)

        #* Formulario
        form_widget = QWidget()
        form_lay = QFormLayout(form_widget)
        form_lay.setContentsMargins(30, 24, 30, 0)
        form_lay.setVerticalSpacing(12)
        form_lay.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        self.api_key_field = QLineEdit(self.config.api_key)
        self.api_key_field.setEchoMode(QLineEdit.EchoMode.Password)
        self.api_key_field.setPlaceholderText("sk-…")

        self.url_field = QLineEdit(self.config.api_url)
        self.model_field = QLineEdit(self.config.model)

        self.prompt_field = QTextEdit()
        self.prompt_field.setPlainText(self.config.system_prompt)
        self.prompt_field.setFixedHeight(90)

        form_lay.addRow("API Key",       self.api_key_field)
        form_lay.addRow("URL endpoint",  self.url_field)
        form_lay.addRow("Modelo",        self.model_field)
        form_lay.addRow("System prompt", self.prompt_field)

        root_lay.addWidget(form_widget)
        root_lay.addStretch()

        #* Footer con botones
        sep2 = QFrame()
        sep2.setFixedHeight(1)
        sep2.setStyleSheet(SEPARATOR_QSS)
        root_lay.addWidget(sep2)

        footer = QFrame()
        footer.setFixedHeight(58)
        footer.setStyleSheet(SETTINGS_FOOTER_QSS)
        footer_lay = QHBoxLayout(footer)
        footer_lay.setContentsMargins(20, 0, 20, 0)
        footer_lay.addStretch()

        cancel_btn = QPushButton("Cancelar")
        cancel_btn.clicked.connect(self.reject)

        save_btn = QPushButton("Guardar cambios")
        save_btn.setObjectName("save")
        save_btn.clicked.connect(self._save)

        footer_lay.addWidget(cancel_btn)
        footer_lay.addWidget(save_btn)
        root_lay.addWidget(footer)

    def _save(self):
        #TODO: Actualiza el ChatConfig y cierra el diálogo con Accept.
        self.config.api_key       = self.api_key_field.text().strip()
        self.config.api_url       = self.url_field.text().strip()
        self.config.model         = self.model_field.text().strip()
        self.config.system_prompt = self.prompt_field.toPlainText().strip()
        self.accept()