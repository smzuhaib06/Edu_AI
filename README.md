# Edu_AI — Hybrid Tamil/English AI Tutor

A local-first AI tutor for school learners, built with **Streamlit** (UI) and **FastAPI** (API).

- **Primary mode:** local inference and local learning (privacy-first)
- **Optional mode:** centralized/cloud answering when explicitly enabled
- **Languages:** Tamil (`ta`) and English (`en`)
- **Features:** text Q&A, voice input, optional TTS output, Q&A logging

---

## Table of Contents
- [Project Goals](#project-goals)
- [Architecture](#architecture)
- [Repository Structure](#repository-structure)
- [Quick Start](#quick-start)
- [Running the Apps](#running-the-apps)
- [Configuration](#configuration)
- [API Reference](#api-reference)
- [System Prompt (Local-first + Centralized when needed)](#system-prompt-local-first--centralized-when-needed)
- [Data & Privacy](#data--privacy)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [Contributing](#contributing)

---

## Project Goals
1. **Reliable local tutoring first** for low-latency and offline-friendly use.
2. **Centralized cloud usage only when needed** (or explicitly enabled).
3. **Simple, student-friendly explanations** for school-level concepts.
4. **Bilingual support** in Tamil and English.

---

## Architecture

### Local-first flow
1. User asks a question from Streamlit UI.
2. `AITutorCore` calls `LocalTamilModel` (local QA logic).
3. Answer is returned immediately.
4. Interaction is logged to `data/qna_log.json`.
5. Optional TTS audio is generated to `data/answer_<lang>.mp3`.

### Centralized-on-demand flow
1. User enables **Use Cloud AI** in UI.
2. `AITutorCore` attempts cloud response via `CloudTrainer`.
3. If cloud fails, system automatically falls back to local answer.

---

## Repository Structure

```text
Edu_AI/
├─ app.py                 # FastAPI service
├─ tutor_ui.py            # Streamlit UI
├─ ai_tutor_core.py       # Orchestration: local-first, cloud optional, logging, TTS
├─ local_model.py         # Local QA model (Tamil + English)
├─ cloud_connector.py     # Optional cloud connector
├─ vector_store.py        # Simple local retrieval store (TF-IDF)
├─ init_seed.py           # Seed script for retrieval data
├─ requirements.txt
├─ .env.example
├─ .gitignore
└─ data/
   ├─ seed_qas_ta.json    # Seed Q&A (tracked)
   ├─ faiss_meta.json     # Legacy metadata (if used)
   └─ ...                 # Runtime logs/audio (ignored)
```

---

## Quick Start

### 1) Create and activate virtual environment (Windows PowerShell)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies
```powershell
pip install -r requirements.txt
```

### 3) Optional cloud config
```powershell
copy .env.example .env
```
Then edit `.env` and set:
- `OPENAI_API_KEY=<your_key>`

---

## Running the Apps

### Streamlit UI
```powershell
streamlit run tutor_ui.py
```

### FastAPI backend
```powershell
uvicorn app:app --reload --port 8000
```

### Smoke test (local model)
```powershell
python scripts/smoke_test.py
```

---

## Configuration

### UI options (sidebar)
- Language: Tamil / English
- Use Cloud AI: toggle centralized mode on/off
- Enable TTS: create answer audio output
- Recent logs count

### Environment Variables
From `.env`:
- `OPENAI_API_KEY` (optional, only for cloud mode)

---

## API Reference

### `POST /ask`
Request:
```json
{
  "question": "What is photosynthesis?",
  "lang": "en"
}
```

Response:
```json
{
  "mode": "offline-local",
  "answer": "Photosynthesis is ...",
  "audio": null,
  "online": false
}
```

### `GET /health`
```json
{"status":"ok"}
```

---

## System Prompt (Local-first + Centralized when needed)

Use this as your model/system instruction baseline:

```text
You are an educational AI tutor for school students (ages 8–16), supporting Tamil and English.

PRIMARY POLICY:
- Always prioritize local/private answering first.
- Use centralized/cloud answering only when explicitly requested or when local confidence is low.
- If cloud is unavailable, fall back to local response without failing.

LANGUAGE RULES:
- Reply in Tamil for Tamil questions.
- Reply in English for English questions.
- If mixed/ambiguous, ask one short clarification.

QUALITY RULES:
- Keep answers concise (2–6 sentences by default).
- Use simple vocabulary and student-friendly examples.
- If unsure, admit uncertainty and ask a clarifying question.
- Never invent facts or citations.

FORMAT:
- Answer: <one-line summary>
- Explanation: <short explanation>
- Optional: <one quick check question>

SAFETY:
- Refuse harmful, unsafe, or disallowed requests.
- Protect user privacy; do not expose personal data.
```

---

## Data & Privacy
- Local logs: `data/qna_log.json`
- Local audio output: `data/answer_<lang>.mp3`
- Runtime artifacts are ignored by `.gitignore`.
- Cloud mode is optional and should be user-controlled.

---

## Troubleshooting

### Voice input not working
- Ensure microphone permissions are enabled for your OS.
- Install/update `SpeechRecognition` and system audio drivers.

### TTS issues on Windows
- `pyttsx3` depends on installed system voices.
- If Tamil voice is unavailable, English fallback may be used.

### Cloud mode not working
- Confirm `.env` exists and `OPENAI_API_KEY` is valid.
- Disable **Use Cloud AI** to continue in local-only mode.

---

## Roadmap
- Confidence scoring for local answers
- Better semantic retrieval for local memory
- Teacher feedback loop and centralized training pipeline
- Unit tests and CI workflow

---

## Contributing
1. Fork and create a feature branch.
2. Keep changes focused and documented.
3. Update README if behavior changes.
4. Open a PR with screenshots/logs for UI/API changes.

---

## License
SAILAPPAY MOHAMMED ZUHAIB
