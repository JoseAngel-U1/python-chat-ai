"""#! Cliente HTTP para hablar con la API del modelo (Ollama / OpenAI-compatible).

    #* Implementa `ApiWorker`, un QObject pensado para correr dentro de un QThread
    #* y emitir el resultado sin bloquear la UI.

    #* Señales:
        #** finished(str) → respuesta completa del modelo
        #** error(str)    → mensaje de error legible
"""
from __future__ import annotations

import json
import urllib.request
from typing import List

from PySide6.QtCore import QObject, Signal

from .models import ChatConfig, Message, message_content_from_response


class ApiWorker(QObject):
    #TODO: Realiza la llamada HTTP en un QThread y emite señales con el resultado.

    finished = Signal(str)   #? respuesta exitosa
    error = Signal(str)      #? mensaje de error

    def __init__(self, config: ChatConfig, history: List[Message], stream: bool = False):
        super().__init__()
        self.config = config
        self.history = history
        self.stream = stream

    #* Demo sin API key:
    def _demo(self, prompt: str) -> str:
        #** Eco simple cuando no hay API key configurada.
        words = prompt.strip().split()
        last = words[-1] if words else ""
        return (
            f"[Modo demo — configura tu API en ⚙ Configuración]\n\n"
            f"Recibido: «{prompt}»\n"
            f"Última palabra: **{last}**\n\n"
            f"Para respuestas reales, abre ⚙ Configuración, pega tu API key "
            f"y guarda los cambios."
        )

    #* Helper: soporta Ollama Y OpenAI-compatible
    def _extract_content(self, data: dict) -> str:
        content = message_content_from_response(data)
        if content is None:
            raise KeyError("Formato de respuesta no reconocido")
        return content

    def run(self):
        try:
            #* Sin API key → modo demo
            if not self.config.api_key:
                self.finished.emit(self._demo(self.history[-1].content))
                return

            payload = {
                "model": self.config.model,
                "messages": [
                    {"role": "system", "content": self.config.system_prompt},
                    *(msg.to_api_dict() for msg in self.history),
                ],
                "stream": self.stream,
            }
            req = urllib.request.Request(
                self.config.api_url,
                data=json.dumps(payload).encode(),
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.config.api_key}",
                },
            )
            with urllib.request.urlopen(req) as resp:
                raw = resp.read().decode()

            #* Parseo defensivo (JSON único o NDJSON)
            try:
                data = json.loads(raw)
                content = self._extract_content(data)
                self.finished.emit(content)
            except (json.JSONDecodeError, KeyError):
                #** Streaming NDJSON (Ollama)
                content = ""
                for line in raw.strip().split("\n"):
                    if not line.strip():
                        continue
                    chunk = json.loads(line)
                    content += chunk.get("message", {}).get("content", "")
                    if chunk.get("done"):
                        break
                self.finished.emit(content)

        except Exception as e:
            self.error.emit(str(e))