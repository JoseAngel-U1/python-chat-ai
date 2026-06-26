<div align="center">

# 💬 Chat AI

**Cliente de escritorio en Python para conversar con LLMs locales (Ollama) o cualquier endpoint compatible con OpenAI.**

Construido con **Python 3.11 + PySide6**, sin frameworks pesados.

---

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-6.5+-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge)
![License](https://img.shields.io/badge/License-Personal-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-MVP-yellow?style=for-the-badge)

[Instalación](#-instalación) · [Uso](#-uso) · [Configuración](#-configuración) · [Roadmap](#-roadmap)

</div>

---

## 📸 Captura de pantalla

<div align="center">

> _Próximamente: captura de la app corriendo_

![Screenshot placeholder](https://via.placeholder.com/900x500/1c1e26/e2e4f0?text=Chat+AI+Screenshot)

</div>

---

## ✨ Características principales

- 💬 **Chat con burbujas** — interfaz nativa Qt, modo oscuro, scroll fluido.
- 🧠 **Markdown + bloques de código** — render básico con detección por triple backtick.
- 🔌 **Ollama y OpenAI-compatible** — mismo cliente, cualquier endpoint.
- ⚡ **UI nunca se congela** — llamadas HTTP en `QThread` con señales Qt.
- 💾 **Exportar conversaciones** — guarda el chat como `.txt` o `.md`.
- ⚙️ **Configuración persistente** — API key, URL, modelo y system prompt en `chat_config.json`.
- 🧪 **Modo demo** — sin API key, responde con un eco (útil para probar la UI).
- 🧩 **Arquitectura limpia** — separación `backend/` (lógica) y `frontend/` (UI).

---

## 🛠️ Tecnologías utilizadas

| Capa | Tecnología |
|---|---|
| Lenguaje | Python 3.11+ |
| GUI | PySide6 (Qt 6.5+) |
| Concurrencia | `QThread` + `QObject` con `Signal`/`Slot` |
| HTTP | `urllib.request` (stdlib, sin dependencias extra) |
| Persistencia | JSON plano en disco |
| Empaquetado de datos | `dataclass` tipadas (`ChatConfig`, `Message`) |

---

## 📦 Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/Chat_IA.git
cd Chat_IA

# 2. Crear y activar un entorno virtual (recomendado)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

La única dependencia es **PySide6 ≥ 6.5**. No requiere compilación ni assets.

---

## 🚀 Uso

```bash
python main.py
```

La primera vez abre en **modo demo**. Para hablar con un modelo real, abre
**⚙ Configuración** desde la cabecera y rellena los 4 campos.

---

## ⚙️ Configuración

Se accede desde el botón **`⚙ Configuración`** en la cabecera. Tiene 4 campos:

| Campo | Descripción | Default |
|---|---|---|
| **API Key** | Token Bearer. Vacío → modo demo. | *(vacío)* |
| **URL endpoint** | URL completa del `/api/chat` o `/v1/chat/completions`. | `http://localhost:11434/api/chat` |
| **Modelo** | Nombre del modelo expuesto por el provider. | `llama3` |
| **System prompt** | Mensaje de sistema que precede al historial. | "Eres un asistente útil…" |

### Ejemplos rápidos

**Ollama local:**
```bash
ollama serve          # en otra terminal
ollama pull llama3
```
- API Key: *(vacía)*
- URL: `http://localhost:11434/api/chat`
- Modelo: `llama3`

**OpenAI:**
- API Key: `sk-…`
- URL: `https://api.openai.com/v1/chat/completions`
- Modelo: `gpt-4o-mini`

---

## 📁 Estructura del proyecto

```
Chat_IA/
├── main.py                  # entry point
├── requirements.txt
├── .gitignore
│
├── backend/                 # lógica NO-visual
│   ├── models.py            # ChatConfig, Message (dataclasses)
│   ├── config.py            # load_config / save_config
│   └── api_client.py        # ApiWorker (HTTP + threading)
│
└── frontend/                # UI con PySide6
    ├── styles.py            # paleta + QSS
    ├── message_bubble.py    # MessageBubble
    ├── settings_dialog.py   # SettingsDialog
    └── main_window.py       # ChatWindow
```

Reglas: `backend/` nunca importa de `frontend/`. `frontend/styles.py` no
importa nada de Qt (es solo strings + dict).

---

## 🌐 Proveedores compatibles

| Provider | Endpoint | API key | Notas |
|---|---|---|---|
| 🟦 **Ollama** | `http://localhost:11434/api/chat` | No | Modo local. |
| 🟢 **OpenAI** | `https://api.openai.com/v1/chat/completions` | Sí (`sk-…`) | Compatible directo. |
| 🟪 **LM Studio** | `http://localhost:1234/v1/chat/completions` | Opcional | Modo OpenAI-compatible. |
| 🟧 **OpenRouter** | `https://openrouter.ai/api/v1/chat/completions` | Sí | Modo OpenAI-compatible. |
| 🟥 **Together / Groq** | sus respectivos endpoints | Sí | Modo OpenAI-compatible. |

Cualquier endpoint que devuelva
`{"choices": [{"message": {"content": "..."}}]}` funciona sin tocar código.

---

## 🗺️ Roadmap

- [ ] 🔁 **Streaming real** con tokens apareciendo palabra a palabra.
- [ ] 💾 **Persistir historial** entre sesiones (`backend/storage.py`).
- [ ] 🧪 **Tests unitarios** para `backend/models.py` y `backend/config.py`.
- [ ] 🧩 **Factory de providers** según `api_url` (auto-detección).
- [ ] 🎨 **Selector de temas** (claro/oscuro/auto).
- [ ] 🖼️ **Render markdown ampliado**: tablas, listas, negritas/cursivas inline.
- [ ] 📦 **Empaquetado** con PyInstaller para distribuir `.exe`/`.app`/`.AppImage`.
- [ ] ⌨️ **Más atajos** (Ctrl+L limpiar, Ctrl+S guardar, Ctrl+K nueva conversación).
- [ ] 🔍 **Búsqueda** dentro del historial de la conversación.

---

## 📄 Licencia

Proyecto personal / portafolio, sin licencia pública definida por ahora.
Si planeas usarlo, forkearlo o contribuir, abre un issue para coordinarlo.

---

<div align="center">

**Hecho con 🐍 Python + 🎨 Qt**

⭐ Si te resulta útil, una estrella ayuda.

</div>
