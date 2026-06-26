# Chat AI

Cliente de escritorio en Python para hablar con modelos LLM locales (Ollama) o
cualquier endpoint compatible con la API de OpenAI (LM Studio, vLLM,
OpenRouter, Together, Groq, etc.). Construido con **Python 3.11 + PySide6**,
sin frameworks pesados.

> **Estado:** MVP personal. Arquitectura pensada para añadir pantallas,
> providers y tests sin reescribir lo existente.

---

## Tabla de contenidos

1. [Características](#1-características)
2. [Captura rápida](#2-captura-rápida)
3. [Requisitos](#3-requisitos)
4. [Instalación](#4-instalación)
5. [Uso](#5-uso)
6. [Configuración de la API](#6-configuración-de-la-api)
7. [Estructura del proyecto](#7-estructura-del-proyecto)
8. [Arquitectura](#8-arquitectura)
9. [Cómo extender](#9-cómo-extender)
10. [Atajos de teclado](#10-atajos-de-teclado)
11. [Proveedores soportados](#11-proveedores-soportados)
12. [Persistencia y archivos generados](#12-persistencia-y-archivos-generados)
13. [Solución de problemas](#13-solución-de-problemas)
14. [Antes de subir a un repositorio](#14-antes-de-subir-a-un-repositorio)
15. [Glosario](#15-glosario)

---

## 1. Características

**Sí incluye:**

- Ventana nativa (Qt) con burbujas de chat, markdown básico y bloques de
  código.
- Cliente HTTP asíncrono (`QThread` + `ApiWorker`) que no congela la UI.
- Soporte de **Ollama** y de cualquier endpoint **OpenAI-compatible**.
- Configuración persistente con 4 campos (API key, URL, modelo, system
  prompt).
- Exportar la conversación a `.txt` / `.md` desde la cabecera.
- Modo demo automático cuando no hay API key (eco del último mensaje).
- Parseo defensivo: JSON único y NDJSON (streaming de Ollama).

**No incluye:**

- No es una app web ni un wrapper de Electron.
- No entrena ni afina modelos: solo consume un endpoint HTTP existente.
- No tiene base de datos: el historial vive en memoria y se exporta si
  quieres conservarlo.

---

## 2. Captura rápida

```
┌────────────────────────────────────────────────────────────────────┐
│  ◈  Chat AI                      ● Listo   Limpiar  Guardar  ⚙  │
├────────────────────────────────────────────────────────────────────┤
│  👤  Tú                                       10:32                │
│      Escribe tu mensaje…                                          │
│                                                                    │
│  ◈  Asistente                                 10:32                │
│      Hola 👋 Estoy listo para ayudarte.                           │
│      ┌──────────────────────────────────────┐                      │
│      │ python                               │                      │
│      │ print("Hola mundo")                  │                      │
│      └──────────────────────────────────────┘                      │
├────────────────────────────────────────────────────────────────────┤
│  ┌───────────────────────────────────────────────────────┐  ┌────┐ │
│  │ Escribe tu mensaje…                                   │  │ ▶  │ │
│  └───────────────────────────────────────────────────────┘  └────┘ │
│                  Enter para enviar · Shift+Enter para nueva línea │
└────────────────────────────────────────────────────────────────────┘
```

---

## 3. Requisitos

| Componente | Versión mínima |
|---|---|
| Python | 3.11 |
| Sistema operativo | Windows 10/11, macOS 12+, Linux con Qt 6 |
| RAM | ~200 MB para la app (el modelo vive en otro proceso) |

La única dependencia de runtime es **PySide6 ≥ 6.5** (ver `requirements.txt`).

---

## 4. Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/Chat_IA.git
cd Chat_IA

# 2. (Recomendado) crear un entorno virtual
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

No hay paso 4. La app no requiere compilación ni assets externos.

---

## 5. Uso

```bash
# Desde la raíz del proyecto
python main.py
```

La primera vez la app abre en **modo demo**: responde con un eco del último
mensaje porque no hay API key configurada. Para hablar con un modelo real,
abre **⚙ Configuración** desde la cabecera y rellena los cuatro campos (ver
siguiente sección).

---

## 6. Configuración de la API

Se accede desde el botón **`⚙  Configuración`** en la cabecera. Tiene 4
campos:

| Campo | Significado | Valor por defecto |
|---|---|---|
| **API Key** | Token Bearer. Si está vacío, la app entra en modo demo. | *(vacío)* |
| **URL endpoint** | URL completa del endpoint `/api/chat` (Ollama) o `/v1/chat/completions` (OpenAI-compatible). | `http://localhost:11434/api/chat` |
| **Modelo** | Nombre del modelo tal como lo expone el provider. | `llama3` |
| **System prompt** | Mensaje de sistema que precede al historial. | "Eres un asistente útil, amigable y conciso. Responde en español." |

Al pulsar **Guardar cambios**:

1. El diálogo se cierra.
2. La configuración se persiste en `chat_config.json` (raíz del proyecto).
3. El indicador de estado cambia:
   - `● Conectado` (verde) si hay API key.
   - `● Sin API` (amarillo) si está vacía.

### Ejemplo con Ollama (local)

```bash
# En otra terminal:
ollama serve
ollama pull llama3
```

Luego en `⚙ Configuración`:

- **API Key**: *(déjala vacía para Ollama local — la app igual la mandará vacía)*
- **URL endpoint**: `http://localhost:11434/api/chat`
- **Modelo**: `llama3`

> Nota: aunque Ollama local no requiere autenticación, la app envía un
> header `Authorization: Bearer …` con la API key que tengas configurada.
> Si te da problemas, prueba a poner cualquier valor en el campo API key
> (por ejemplo `ollama`) en lugar de dejarla vacía.

### Ejemplo con OpenAI

- **API Key**: `sk-…`
- **URL endpoint**: `https://api.openai.com/v1/chat/completions`
- **Modelo**: `gpt-4o-mini`

---

## 7. Estructura del proyecto

```
Chat_IA/
├── main.py                  ← entry point: crea QApplication y abre ChatWindow
├── requirements.txt         ← única dependencia: PySide6
├── chat_config.json         ← generado al guardar (NO commitearlo)
├── README.md                ← este archivo
├── .gitignore               ← excluye chat_config.json, venv, __pycache__, etc.
│
├── backend/                 ← lógica NO-visual (red, datos, persistencia)
│   ├── __init__.py
│   ├── models.py            ← dataclasses ChatConfig, Message + helpers
│   ├── config.py            ← load_config() / save_config() sobre chat_config.json
│   └── api_client.py        ← ApiWorker: HTTP a Ollama / OpenAI-compatible
│
└── frontend/                ← UI con PySide6
    ├── __init__.py
    ├── styles.py            ← paleta COLORS + todos los QSS
    ├── message_bubble.py    ← MessageBubble(QFrame): una burbuja de chat
    ├── settings_dialog.py   ← SettingsDialog(QDialog): modal de configuración
    └── main_window.py       ← ChatWindow(QMainWindow): orquesta todo
```

### Quién importa a quién

```
main.py
  └─→ frontend.main_window.ChatWindow
        ├─→ frontend.message_bubble.MessageBubble
        │     └─→ frontend.styles (COLORS + QSS)
        ├─→ frontend.settings_dialog.SettingsDialog
        │     └─→ backend.models.ChatConfig
        │     └─→ frontend.styles
        ├─→ backend.api_client.ApiWorker
        │     └─→ backend.models (ChatConfig, Message, message_content_from_response)
        ├─→ backend.config (load_config / save_config)
        │     └─→ backend.models.ChatConfig
        └─→ backend.models.Message
```

Reglas:

- `backend/` **nunca** importa de `frontend/`.
- `frontend/` puede importar de `backend/` y de sus propios módulos.
- `frontend.styles` no importa nada de PySide6 → es solo strings y un dict.

---

## 8. Arquitectura

### Hilo de UI vs hilo de red

```
ChatWindow (UI thread)
    │
    │  1. _send_message() lee el input, pinta la burbuja "user"
    │     y bloquea send_btn / input_field.
    │
    │  2. Construye un QThread + un ApiWorker, conecta señales:
    │        worker.finished → _on_response
    │        worker.error    → _on_error
    │        worker.*        → thread.quit
    │
    ├──→ QThread.start()
    │        │
    │        └──→ ApiWorker.run()  ← se ejecuta en el hilo secundario
    │              ├─ Sin API key → emite finished(modo demo)
    │              └─ Con API key → HTTP POST a api_url, parsea JSON/NDJSON
    │                               y emite finished(content) | error(msg)
    │
    │  3. La señal vuelve al hilo de UI. _on_response pinta la burbuja "ai",
    │     reactiva el input y vuelve a status "● Listo".
```

`ApiWorker` **no** toca widgets. Solo emite `Signal(str)`. Esto es lo que
permite que la UI siga respondiendo (scrollear, redimensionar, etc.) mientras
el modelo piensa.

### Modelo de datos en memoria

| Dataclass | Vive en | Propósito |
|---|---|---|
| `ChatConfig` | `backend/models.py` | Los 4 campos de configuración, con `to_dict()` / `from_dict()`. |
| `Message` | `backend/models.py` | Un turno (`role` + `content`), con `to_api_dict()`. |

`chat_config.json` se serializa como dict plano en disco, pero `load_config()`
lo envuelve en `ChatConfig`. El historial (`self.history: list[Message]`) solo
vive en memoria.

### Formato de la petición HTTP

`ApiWorker.run()` arma este `payload` (compatible con Ollama y OpenAI):

```json
{
  "model": "llama3",
  "messages": [
    { "role": "system",    "content": "<system_prompt de la config>" },
    { "role": "user",      "content": "..." },
    { "role": "assistant", "content": "..." }
  ],
  "stream": false
}
```

Y espera, **en este orden de preferencia**:

1. JSON único con `message.content` (Ollama no-stream).
2. JSON único con `choices[0].message.content` (OpenAI no-stream).
3. NDJSON línea por línea (Ollama stream).

Si ninguno encaja → `error("Formato de respuesta no reconocido")`.

### Render de mensajes con bloques de código

`MessageBubble._render_content()` divide el texto por ``` y alterna:

- Segmentos en índice **par** → `QLabel` con word-wrap (texto normal).
- Segmentos en índice **impar** → un `QFrame` con fondo `surface2` y el código
  en color `text_code`, monoespaciado. La primera línea del bloque se trata
  como pista de lenguaje (`python`, `js`, …).

No es markdown completo: ni tablas, ni imágenes, ni listas anidadas. Solo
texto + bloques de código.

---

## 9. Cómo extender

### Añadir un nuevo provider (p. ej. Anthropic directo)

`backend/api_client.py` centraliza toda la red. Tres opciones, de menos a más
invasiva:

1. **Reusar el endpoint OpenAI-compatible** que muchos providers exponen
   (Together, Groq, OpenRouter, etc.). Solo cambia `api_url`, `model` y la
   API key. **No requiere código.**
2. **Añadir una rama en `message_content_from_response`** (en
   `backend/models.py`) para un nuevo formato de respuesta (p. ej.
   Anthropic devuelve `content[0].text`).
3. **Crear un nuevo `ApiWorker`** por provider y un factory
   (`backend/api_client.py:get_worker(config, history)` que elija según
   `api_url`). Mantén la misma interfaz `finished(str) / error(str)`.

### Añadir un nuevo widget

1. Crear `frontend/mi_widget.py` con un `QFrame` o `QDialog` propio.
2. Estilos → `frontend/styles.py` (constantes `*_QSS`).
3. Si necesita datos → un módulo nuevo en `backend/`.
4. Importar y componer desde `frontend/main_window.py`.

### Cambiar la paleta de colores

`frontend/styles.py` tiene el dict `COLORS` arriba del todo. **Un solo punto
de cambio.** Todas las constantes QSS se interpolan a partir de él, así que
modificar `COLORS["accent"]` repinta botones primarios, focus de inputs,
scrollbars, etc.

### Añadir tests

Los módulos de `backend/` no importan PySide6 excepto `api_client.py`
(que usa `QObject`/`Signal`). Para testear:

- `backend/models.py` y `backend/config.py` → tests puros de Python, sin Qt.
- `backend/api_client.py` → mockear `urllib.request.urlopen`.
- `frontend/*` → necesitan un display (Qt offscreen) o `pytest-qt`.

### Persistir el historial entre sesiones

Hoy `self.history = []` en `ChatWindow.__init__`. Para guardarlo:

1. `backend/storage.py` con `load_history() -> list[Message]`
   y `save_history(list[Message])`.
2. Llamarlos desde `ChatWindow.__init__`, `_clear_chat` y `_on_response`.

---

## 10. Atajos de teclado

| Atajo | Acción | Dónde está |
|---|---|---|
| **Enter** en el input | Enviar mensaje | `frontend/main_window.py:eventFilter` |
| **Shift + Enter** en el input | Insertar nueva línea (no envía) | idem |
| **Clic en `Enviar ▶`** | Enviar mensaje | `_send_message` |

El `eventFilter` de la ventana principal intercepta la tecla solo cuando el
objeto es `self.input_field`. Para añadir más atajos (Ctrl+L para limpiar,
Ctrl+S para guardar, etc.) edita ese mismo método.

---

## 11. Proveedores soportados

| Provider | URL endpoint | ¿Necesita API key? | Notas |
|---|---|---|---|
| **Ollama (local)** | `http://localhost:11434/api/chat` | No* | *Mandar Bearer vacío puede dar 401 según versión. |
| **OpenAI** | `https://api.openai.com/v1/chat/completions` | Sí (`sk-…`) | Compatible directo. |
| **LM Studio** | `http://localhost:1234/v1/chat/completions` | Opcional | Modo OpenAI-compatible. |
| **OpenRouter** | `https://openrouter.ai/api/v1/chat/completions` | Sí | Modo OpenAI-compatible. |
| **Together / Groq** | sus respectivos endpoints | Sí | Modo OpenAI-compatible. |

Cualquier endpoint que devuelva JSON con la forma
`{"choices": [{"message": {"content": "..."}}]}` debería funcionar sin tocar
código.

---

## 12. Persistencia y archivos generados

| Archivo | Cuándo se crea | Quién lo escribe |
|---|---|---|
| `chat_config.json` | Al pulsar **Guardar** en el diálogo de configuración. | `backend/config.save_config()` |
| `chat_AAAA_MM_DD_HHMMSS.txt` | Al pulsar **Guardar chat** en la cabecera. | `ChatWindow._save_chat()` |

Ambos viven junto a `main.py` (raíz del proyecto). No hay caché, ni base de
datos, ni archivos en `AppData/`.

> ⚠️ **`chat_config.json` contiene tu API key en texto plano.** El proyecto
> incluye un `.gitignore` que lo excluye del repositorio. **Nunca** lo subas
> a GitHub ni lo compartas: cualquier persona con esa key puede usar tu
> cuenta del proveedor LLM. Si accidentalmente lo commiteaste, rótala
> inmediatamente desde el panel del proveedor.

---

## 13. Solución de problemas

### `ModuleNotFoundError: No module named 'PySide6'`

No instalaste las dependencias.

```bash
pip install -r requirements.txt
```

### `NameError: name 'QDialog' is not defined`

Falta el import en `frontend/main_window.py`. Asegúrate de que el bloque
`from PySide6.QtWidgets import (...)` incluye `QDialog`.

### La ventana abre pero no responde al enviar

- Mira el indicador de estado: `● Error` indica fallo HTTP.
- Abre `⚙ Configuración` y comprueba URL, modelo y API key.
- Si usas Ollama local, asegúrate de que `ollama serve` está corriendo y de
  que hiciste `ollama pull <modelo>`.

### Bloques de código no se ven destacados

El render detecta triple backtick `` ``` ``. Si el modelo responde con
backticks simples o comillas distintas, no se formatea. Pídele al modelo que
use explícitamente ```` ```python ````.

### El chat está vacío pero `history` tiene mensajes

`_clear_chat()` borra solo los widgets del layout. Si añadiste lógica
custom, asegúrate de limpiar también `self.history = []`.

---

## 14. Antes de subir a un repositorio

Antes de hacer tu primer `git push`, revisa esta checklist. Los puntos 1 y 2
son **críticos** para no exponer credenciales.

### 1. No commitear `chat_config.json`

Este archivo contiene tu API key en texto plano. El proyecto incluye un
`.gitignore` que ya lo excluye, pero verifícalo:

```bash
# Debe decir que está ignorado:
git check-ignore -v chat_config.json

# Si NO lo ignora, algo está mal — no continúes sin arreglarlo.
```

Si por error ya lo subiste:

1. **Rota la API key** desde el panel del proveedor (es lo urgente).
2. Reescribe el historial de git:
   ```bash
   # Con git-filter-repo (recomendado):
   git filter-repo --path chat_config.json --invert-paths
   git push --force
   ```
3. Verifica que ya no aparece:
   `git log --all --full-history -- chat_config.json`

### 2. No commitear historiales exportados

Los archivos `chat_*.txt` y `chat_*.md` (generados por **Guardar chat**)
pueden contener conversaciones privadas. El `.gitignore` los excluye, pero si
los creaste antes de tener `.gitignore`, revisa con:

```bash
git status
```

### 3. Elegir una licencia

El proyecto no declara licencia. Si lo haces público en GitHub, sin licencia
los demás **no tienen permiso legal** de usarlo, forkearlo ni contribuir.
Opciones comunes: `MIT` (permisiva), `Apache-2.0` (permisiva con patente),
`GPL-3.0` (copyleft). Crea un `LICENSE` en la raíz.

### 4. Revisar el árbol antes del primer commit

```bash
# Mira qué se va a commitear:
git status

# Si ves algo inesperado, añade un patrón a .gitignore
# y vuelve a comprobarlo.
```

### 5. Sanity check final

```bash
# Confirma que nada sensible quedó en el staging area:
git diff --staged | grep -iE "api[_-]?key|secret|token|password"
# (No debe imprimir nada.)
```

---

## 15. Glosario

| Término | Significado aquí |
|---|---|
| **Provider** | Servicio que expone un endpoint HTTP de chat (Ollama, OpenAI…). |
| **Worker** | `QObject` que vive en un `QThread` y hace trabajo pesado (red, I/O). |
| **Burbuja** | Un `MessageBubble` individual dentro del scroll del chat. |
| **QSS** | Qt Style Sheets: equivalente Qt a CSS. Vive en `frontend/styles.py`. |
| **Modo demo** | Cuando `api_key == ""`, la app no llama a ningún endpoint y responde con un eco. |
| **NDJSON** | JSON delimitado por saltos de línea. Es lo que emite Ollama cuando `stream: true`. |

---

**Licencia:** proyecto personal, sin licencia pública definida. Ver
[sección 14](#14-antes-de-subir-a-un-repositorio) si planeas publicarlo.
**Stack:** Python 3.11 · PySide6 6.5+