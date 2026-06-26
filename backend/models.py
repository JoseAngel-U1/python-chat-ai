"""#! Modelos de datos del chat.

    #* Contiene los dataclasses que representan la información que viaja
    #* entre la UI y la capa de red (API).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ChatConfig:
    #TODO: Configuración persistente del usuario (se guarda en chat_config.json).

    api_key: str = ""
    api_url: str = "http://localhost:11434/api/chat"
    model: str = "llama3"
    system_prompt: str = "Eres un asistente útil, amigable y conciso. Responde en español."

    def to_dict(self) -> dict:
        return {
            "api_key": self.api_key,
            "api_url": self.api_url,
            "model": self.model,
            "system_prompt": self.system_prompt,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "ChatConfig":
        return cls(
            api_key=data.get("api_key", ""),
            api_url=data.get("api_url", "http://localhost:11434/api/chat"),
            model=data.get("model", "llama3"),
            system_prompt=data.get(
                "system_prompt",
                "Eres un asistente útil, amigable y conciso. Responde en español.",
            ),
        )


@dataclass
class Message:
    #TODO: Un mensaje individual del historial de conversación.

    role: str  #? "user" | "assistant" | "system"
    content: str

    def to_api_dict(self) -> dict:
        #* Devuelve el formato esperado por las APIs (Ollama / OpenAI).
        return {"role": self.role, "content": self.content}

    @classmethod
    def from_api_dict(cls, data: dict) -> "Message":
        return cls(role=data.get("role", "assistant"), content=data.get("content", ""))


def message_content_from_response(data: dict) -> Optional[str]:
    """#! Extrae el contenido de un mensaje desde la respuesta de la API.

        #* Soporta:
            #** - Formato Ollama:      {"message": {"content": "..."}}
            #** - Formato OpenAI:      {"choices": [{"message": {"content": "..."}}]}
    """
    #* Ollama:
    if isinstance(data.get("message"), dict) and "content" in data["message"]:
        return data["message"]["content"]
    #* OpenAI-compatible:
    choices = data.get("choices")
    if choices and isinstance(choices, list):
        first = choices[0]
        if isinstance(first, dict) and isinstance(first.get("message"), dict):
            return first["message"].get("content")
    return None