"""#! Ventana principal del Chat AI.

    #* Orquesta header, área de mensajes, área de input, manejo de teclado
    #* (Enter / Shift+Enter) y la llamada asíncrona a la API vía `ApiWorker`.
"""
from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QEvent, QThread, QTimer, Qt
from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import (
    QDialog,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from backend.api_client import ApiWorker
from backend.config import load_config, save_config
from backend.models import Message

from .message_bubble import MessageBubble
from .settings_dialog import SettingsDialog
from .styles import (
    CHAT_WIDGET_QSS,
    COLORS,
    GHOST_BTN_QSS,
    GLOBAL_QSS,
    HEADER_FRAME_QSS,
    INPUT_AREA_QSS,
    INPUT_FIELD_QSS,
    INPUT_HINT_QSS,
    LOGO_ICON_QSS,
    LOGO_TEXT_QSS,
    PRIMARY_BTN_QSS,
    SEND_BUTTON_QSS,
    SEPARATOR_QSS,
    STATUS_LBL_QSS,
)

#!  VENTANA PRINCIPAL:
class ChatWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.config = load_config()
        self.history: list[Message] = [] #? historial de mensajes para la API
        self._worker_thread: QThread | None = None
        self._worker: ApiWorker | None = None

        self.setWindowTitle("Chat AI")
        self.resize(1060, 780)
        self.setMinimumSize(720, 520)
        self._apply_global_style()
        self._build_ui()
        self._post_welcome()

    #TODO:  ESTILOS GLOBALES
    def _apply_global_style(self):
        #* Aplica el QSS global de la aplicación.
        self.setStyleSheet(GLOBAL_QSS)

    #TODO:  CONSTRUCCIÓN DE LA UI
    def _build_ui(self):
        central = QWidget()
        central.setObjectName("central")
        self.setCentralWidget(central)

        main_lay = QVBoxLayout(central)
        main_lay.setContentsMargins(0, 0, 0, 0)
        main_lay.setSpacing(0)

        main_lay.addWidget(self._build_header())
        main_lay.addWidget(self._build_separator())
        main_lay.addWidget(self._build_chat_area(), stretch=1)
        main_lay.addWidget(self._build_separator())
        main_lay.addWidget(self._build_input_area())

    #* Header 
    def _build_header(self) -> QFrame:
        #** Barra superior: logo, estado y acciones.
        frame = QFrame()
        frame.setFixedHeight(62)
        frame.setStyleSheet(HEADER_FRAME_QSS)#?1

        lay = QHBoxLayout(frame)
        lay.setContentsMargins(22, 0, 18, 0)

        #** Logo (icono + texto en un sub-frame)
        logo_frame = QWidget()
        logo_lay   = QHBoxLayout(logo_frame)
        logo_lay.setContentsMargins(0, 0, 0, 0)
        logo_lay.setSpacing(6)
        icon_lbl = QLabel("◈")
        icon_lbl.setStyleSheet(LOGO_ICON_QSS) #?4
        text_lbl = QLabel("Chat AI")
        text_lbl.setStyleSheet(LOGO_TEXT_QSS) #?3
        logo_lay.addWidget(icon_lbl)
        logo_lay.addWidget(text_lbl)
        lay.addWidget(logo_frame)

        #** Indicador de estado
        self.status_lbl = QLabel("● Listo")
        self.status_lbl.setStyleSheet(f"color: {COLORS['success']}; {STATUS_LBL_QSS}")#? 5
        lay.addWidget(self.status_lbl)

        lay.addStretch()

        #** Botones de acción
        for label, slot, primary in [
            ("Limpiar",          self._clear_chat,    False),
            ("Guardar chat",     self._save_chat,     False),
            ("⚙  Configuración", self._open_settings, True),
        ]:
            btn = QPushButton(label)
            btn.setStyleSheet(PRIMARY_BTN_QSS if primary else GHOST_BTN_QSS)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(slot)
            lay.addWidget(btn)

        return frame

    #* Área de mensajes 
    def _build_chat_area(self) -> QScrollArea:
        """
            #** QScrollArea que contiene un QWidget vertical donde se apilan
            #**las burbujas de mensaje dinámicamente.
        """
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.chat_widget = QWidget()
        self.chat_widget.setStyleSheet(CHAT_WIDGET_QSS)

        self.chat_layout = QVBoxLayout(self.chat_widget)
        self.chat_layout.setContentsMargins(0, 8, 0, 8)
        self.chat_layout.setSpacing(0)
        self.chat_layout.addStretch()   #? empuja los mensajes hacia arriba al inicio

        self.scroll_area.setWidget(self.chat_widget)
        return self.scroll_area

    #* Área de input
    def _build_input_area(self) -> QFrame:
        #** Zona inferior: campo de texto multilínea y botón de enviar.
        frame = QFrame()
        frame.setFixedHeight(120)
        frame.setStyleSheet(INPUT_AREA_QSS)

        outer = QVBoxLayout(frame)
        outer.setContentsMargins(20, 12, 20, 10)
        outer.setSpacing(6)

        #** Fila: campo + botón
        row = QHBoxLayout()
        row.setSpacing(12)

        #** Campo de texto
        self.input_field = QTextEdit()
        self.input_field.setPlaceholderText("Escribe tu mensaje…")
        self.input_field.setFixedHeight(72)
        self.input_field.setStyleSheet(INPUT_FIELD_QSS)

        #** Interceptar Enter / Shift+Enter en el input
        self.input_field.installEventFilter(self)

        #** Botón enviar
        self.send_btn = QPushButton("Enviar  ▶")
        self.send_btn.setFixedSize(110, 72)
        self.send_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.send_btn.setStyleSheet(SEND_BUTTON_QSS)
        self.send_btn.clicked.connect(self._send_message)

        row.addWidget(self.input_field)
        row.addWidget(self.send_btn)
        outer.addLayout(row)

        #** Texto de ayuda
        hint = QLabel("Enter para enviar  ·  Shift + Enter para nueva línea")
        hint.setStyleSheet(INPUT_HINT_QSS)
        hint.setAlignment(Qt.AlignmentFlag.AlignRight)
        outer.addWidget(hint)

        return frame

    def _build_separator(self) -> QFrame:
        #** Línea horizontal de 1 px como separador visual.
        sep = QFrame()
        sep.setFixedHeight(1)
        sep.setStyleSheet(SEPARATOR_QSS)
        return sep

    #!  INTERCEPTOR DE TECLADO (Enter / Shift+Enter en el input)
    def eventFilter(self, obj, event):
        """#TODO: Captura la tecla Enter en el campo de texto:
                #*- Enter solo   → enviar mensaje
                #*- Shift+Enter  → insertar salto de línea (comportamiento por defecto)
        """
        if obj is self.input_field and event.type() == QEvent.Type.KeyPress:
            key  = event.key()
            mods = event.modifiers()
            enter_keys = (Qt.Key.Key_Return, Qt.Key.Key_Enter)
            if key in enter_keys and not (mods & Qt.KeyboardModifier.ShiftModifier):
                self._send_message()
                return True   # consumir el evento (no insertar newline)
        return super().eventFilter(obj, event)

    #! MENSAJES:
    def _add_message(self, sender: str, text: str):
        """
            #* Inserta una burbuja de mensaje en el layout del chat
            #* y hace scroll hasta el final.
        """
        #** Quitar el stretch inicial la primera vez que haya mensajes
        if self.chat_layout.count() == 1:
            self.chat_layout.takeAt(0)   #? remove the initial stretch

        bubble = MessageBubble(sender, text)
        self.chat_layout.addWidget(bubble)

        #** Scroll al final en el próximo ciclo de eventos
        QTimer.singleShot(30, self._scroll_to_bottom)

    def _scroll_to_bottom(self):
        sb = self.scroll_area.verticalScrollBar()
        sb.setValue(sb.maximum())

    def _set_status(self, text: str, color: str):
        self.status_lbl.setText(text)
        self.status_lbl.setStyleSheet(f"color: {color}; {STATUS_LBL_QSS}")

    #! ENVÍO DE MENSAJES Y LLAMADA A LA API:
    def _send_message(self):
        #* Lee el input, muestra el mensaje del usuario e inicia el worker.
        text = self.input_field.toPlainText().strip()
        if not text or not self.send_btn.isEnabled():
            return

        self.input_field.clear()
        self._add_message("user", text)
        self.history.append(Message(role="user", content=text))

        #* Bloquear UI
        self.send_btn.setEnabled(False)
        self.input_field.setEnabled(False)
        self._set_status("● Generando…", COLORS["warning"])

        #* Crear worker + hilo y conectar señales
        self._worker_thread = QThread()
        self._worker = ApiWorker(self.config, list(self.history), stream=False)
        self._worker.moveToThread(self._worker_thread)

        self._worker_thread.started.connect(self._worker.run)
        self._worker.finished.connect(self._on_response)
        self._worker.error.connect(self._on_error)
        self._worker.finished.connect(self._worker_thread.quit)
        self._worker.error.connect(self._worker_thread.quit)

        self._worker_thread.start()

    def _on_response(self, response: str):
        #** Recibe la respuesta del worker y la muestra en el chat.
        self._add_message("ai", response)
        self.history.append(Message(role="assistant", content=response))
        self._enable_input()
        self._set_status("● Listo", COLORS["success"])

    def _on_error(self, error: str):
        #** Muestra el error en consola y reactiva la UI.
        self._add_message("ai", f"⚠  Error al contactar la API:\n{error}")
        self._enable_input()
        self._set_status("● Error", COLORS["error"])

    def _enable_input(self):
        self.send_btn.setEnabled(True)
        self.input_field.setEnabled(True)
        self.input_field.setFocus()

    #!  ACCIONES DE LA BARRA DE HERRAMIENTAS:
    def _clear_chat(self):
        #TODO: Elimina todos los mensajes del área de chat.
        reply = QMessageBox.question(
            self, "Limpiar conversación",
            "¿Quieres borrar todos los mensajes?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            #* Eliminar todas las burbujas del layout
            while self.chat_layout.count():
                item = self.chat_layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()
            #* Restaurar el stretch inicial
            self.chat_layout.addStretch()
            self.history = []
            self._add_message("ai", "Conversación reiniciada. ¿En qué te ayudo?")

    def _save_chat(self):
        #TODO: Exporta el historial como texto plano.
        path, _ = QFileDialog.getSaveFileName(
            self, "Guardar conversación",
            f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            "Texto (*.txt);;Markdown (*.md);;Todos (*.*)",
        )
        if not path:
            return
        try:
            lines = []
            for msg in self.history:
                role = "Tú" if msg.role == "user" else "Asistente"
                lines.append(f"[{role}]\n{msg.content}\n")
            Path(path).write_text("\n".join(lines), encoding="utf-8")
            QMessageBox.information(self, "Guardado", f"Conversación guardada en:\n{path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo guardar:\n{e}")

    def _open_settings(self):
        #TODO: Abre el diálogo de configuración.
        dlg = SettingsDialog(self.config, self)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.config = dlg.config
            ok, msg = save_config(self.config)
            if not ok:
                QMessageBox.critical(self, "Error", f"No se pudo guardar:\n{msg}")
                return
            if self.config.api_key:
                self._set_status("● Conectado", COLORS["success"])
            else:
                self._set_status("● Sin API", COLORS["warning"])
            QMessageBox.information(self, "Guardado", "Configuración guardada ✓")

    #! MENSAJE DE BIENVENIDA:
    def _post_welcome(self):
        self._add_message(
            "ai",
            "Hola 👋  Estoy listo para ayudarte.\n\n"
            "Escribe tu mensaje abajo y pulsa Enter para enviar.\n"
            "Shift + Enter inserta una nueva línea.\n"
            "Si aún no configuraste tu API, responderé en modo demostración.",
        )


#! Punto de entrada (para `python main.py`):
if __name__ == "__main__":
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    app.setStyle("Fusion")   #? base neutral; QSS toma el control visual
    win = ChatWindow()
    win.show()
    sys.exit(app.exec())