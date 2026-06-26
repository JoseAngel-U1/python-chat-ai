"""#! Persistencia de la configuración del chat en disco.

    #* Mantiene `chat_config.json` en la raíz del proyecto. La estructura en
    #* disco sigue siendo un dict plano con 4 claves, pero en memoria se
    #* representa con `ChatConfig` (dataclass tipada).
"""
from __future__ import annotations

import json
from pathlib import Path

from .models import ChatConfig

#! El archivo vive junto a main.py (raíz del proyecto).
CONFIG_FILE = Path("chat_config.json")


def load_config() -> ChatConfig:
    """#TODO: Lee la configuración desde `chat_config.json`.

        #*Si el archivo no existe o está corrupto, devuelve los defaults.
    """
    if CONFIG_FILE.exists():
        try:
            return ChatConfig.from_dict(json.loads(CONFIG_FILE.read_text()))
        except Exception:
            pass
    return ChatConfig()


def save_config(config: ChatConfig) -> tuple[bool, str]:
    """#TODO: Guarda la configuración en `chat_config.json`.

        #* Devuelve (ok, mensaje). `mensaje` es la ruta en caso de éxito o
        #* el detalle del error en caso de fallo.
    """
    try:
        CONFIG_FILE.write_text(json.dumps(config.to_dict(), indent=2))
        return True, str(CONFIG_FILE)
    except Exception as e:
        return False, str(e)