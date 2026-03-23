# import os
# import json
# import datetime
# import requests
# from dotenv import load_dotenv

# # --- Load ENV ---
# load_dotenv()
# OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "").strip()

# # --- TTS ---
# try:
#     import pyttsx3
#     TTS_OFFLINE_AVAILABLE = True
# except ImportError:
#     TTS_OFFLINE_AVAILABLE = False

# from gtts import gTTS

# # --- Local Vector DB ---
# from vector_store import LocalVectorStore

# # --- GPT4All ---
# from gpt4all import GPT4All

# BASE_DIR = os.path.dirname(__file__)
# MODEL_PATH = os.path.join(BASE_DIR, "models", "ggml-gpt4all-l13b-snoozy.bin")

# store = LocalVectorStore()
# LOG_FILE = os.path.join(BASE_DIR, "data", "student_logs.json")
# os.makedirs(os.path.join(BASE_DIR, "data"), exist_ok=True)

# # ----------------- Logging -----------------
# def log_interaction(question, answer, lang, voice):
#     record = {
#         "time": datetime.datetime.now().isoformat(),
#         "question": question,
#         "answer": answer,
#         "lang": lang,
#         "voice": voice
#     }
#     if os.path.exists(LOG_FILE):
#         with open(LOG_FILE, "r", encoding="utf-8") as f:
#             logs = json.load(f)
#     else:
#         logs = []
#     logs.append(record)
#     with open(LOG_FILE, "w", encoding="utf-8") as f:
#         json.dump(logs, f, ensure_ascii=False, indent=2)

# # ----------------- Online Check -----------------
# def is_online_openai(timeout=3):
#     if not OPENAI_API_KEY:
#         return False
#     try:
#         resp = requests.get(
#             "https://api.openai.com/v1/models",
#             headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
#             timeout=timeout
#         )
#         return resp.status_code == 200
#     except:
#         return False

# # ----------------- Online Answer -----------------
# def generate_online_answer(question, lang="ta"):
#     from openai import OpenAI
#     client = OpenAI(api_key=OPENAI_API_KEY)

#     system_prompt = (
#         f"You are a helpful tutor for school students. "
#         f"Answer clearly in {'Tamil' if lang=='ta' else 'English'}, "
#         "use simple language and short examples. "
#         "If the question is ambiguous ask one clarifying question. "
#         "Keep answer friendly and short."
#     )

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o",
#             messages=[
#                 {"role": "system", "content": system_prompt},
#                 {"role": "user", "content": question}
#             ],
#             temperature=0.3,
#             max_tokens=400
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"Online AI error: {str(e)}"

# # ----------------- Offline Answer -----------------
# def generate_offline_answer(question, lang="ta"):
#     try:
#         model = GPT4All(model=MODEL_PATH, device="cpu")
#         with model.chat_session():
#             system_prompt = (
#                 f"You are an offline tutor for school students. "
#                 f"Answer in {'Tamil' if lang=='ta' else 'English'} clearly and simply."
#             )
#             response = model.generate(
#                 prompt=system_prompt + "\n\nQ: " + question + "\nA:",
#                 temp=0.3,
#                 max_tokens=400
#             )
#             return response.strip()
#     except Exception as e:
#         return f"Offline AI error: {str(e)}"

# # ----------------- TTS -----------------
# def tts_save(text, filename="data/answer.mp3", lang="ta", voice="female", offline_fallback=True):
#     try:
#         tts = gTTS(text=text, lang=lang)
#         os.makedirs(os.path.dirname(filename), exist_ok=True)
#         tts.save(filename)
#         return filename
#     except Exception as e:
#         if offline_fallback and TTS_OFFLINE_AVAILABLE:
#             print(f"gTTS failed ({e}), using pyttsx3 offline TTS...")
#             engine = pyttsx3.init()
#             engine.setProperty("rate", 150)
#             voices = engine.getProperty('voices')
#             engine.setProperty('voice', voices[1].id if voice=="female" else voices[0].id)
#             os.makedirs(os.path.dirname(filename), exist_ok=True)
#             engine.save_to_file(text, filename)
#             engine.runAndWait()
#             return filename
#         else:
#             print(f"TTS failed: {e}")
#             return None

# # ----------------- Main Ask -----------------
# def ask(question, lang="ta", use_tts=True, voice="female", similarity_threshold=0.68):
#     online = is_online_openai()

#     if online:
#         answer = generate_online_answer(question, lang=lang)
#         mode = "online"
#     else:
#         results = store.query(question, top_k=3)
#         if results and results[0]["score"] >= similarity_threshold:
#             answer = results[0]["metadata"]["answer"]
#             mode = "offline-retrieval"
#         else:
#             answer = generate_offline_answer(question, lang=lang)
#             mode = "offline-generation"

#     combined = question + " ANSWER: " + answer
#     meta = {"time": datetime.datetime.now().isoformat(), "question": question, "answer": answer, "lang": lang}
#     try:
#         store.add(combined, meta)
#     except Exception as e:
#         print("Warning: failed to save to local vector store:", e)

#     log_interaction(question, answer, lang, voice)

#     audio = tts_save(answer, filename=f"data/answer_{lang}.mp3", lang=lang, voice=voice) if use_tts else None

#     return {"mode": mode, "answer": answer, "audio": audio, "online": online}

# # ----------------- Load Logs -----------------
# def load_logs():
#     if os.path.exists(LOG_FILE):
#         with open(LOG_FILE, "r", encoding="utf-8") as f:
#             return json.load(f)
#     return []

# import os, json, datetime, requests
# from dotenv import load_dotenv
# from vector_store import LocalVectorStore
# from local_model import LocalTamilModel
# from cloud_connector import CloudTrainer

# # --- TTS ---
# try:
#     import pyttsx3
#     TTS_OFFLINE_AVAILABLE = True
# except ImportError:
#     TTS_OFFLINE_AVAILABLE = False
# from gtts import gTTS

# load_dotenv()
# OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "").strip()

# # Data storage
# store = LocalVectorStore()
# LOG_FILE = "data/student_logs.json"
# os.makedirs("data", exist_ok=True)

# # ---------------- Logging ----------------
# def log_interaction(question, answer, lang, voice, mode):
#     record = {
#         "time": datetime.datetime.now().isoformat(),
#         "question": question,
#         "answer": answer,
#         "lang": lang,
#         "voice": voice,
#         "mode": mode
#     }
#     if os.path.exists(LOG_FILE):
#         with open(LOG_FILE, "r", encoding="utf-8") as f:
#             logs = json.load(f)
#     else:
#         logs = []
#     logs.append(record)
#     with open(LOG_FILE, "w", encoding="utf-8") as f:
#         json.dump(logs, f, ensure_ascii=False, indent=2)

# # ---------------- Check Internet ----------------
# def is_online(timeout=3):
#     if not OPENAI_API_KEY:
#         return False
#     try:
#         r = requests.get("https://api.openai.com/v1/models",
#                          headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
#                          timeout=timeout)
#         return r.status_code == 200
#     except:
#         return False

# # ---------------- TTS ----------------
# def tts_save(text, filename="data/answer.mp3", lang="ta", voice="female", offline_fallback=True):
#     try:
#         tts = gTTS(text=text, lang=lang)
#         os.makedirs(os.path.dirname(filename), exist_ok=True)
#         tts.save(filename)
#         return filename
#     except Exception as e:
#         if offline_fallback and TTS_OFFLINE_AVAILABLE:
#             print(f"gTTS failed ({e}), using pyttsx3 offline TTS...")
#             engine = pyttsx3.init()
#             engine.setProperty("rate", 150)
#             voices = engine.getProperty('voices')
#             engine.setProperty('voice', voices[1].id if voice=="female" else voices[0].id)
#             engine.save_to_file(text, filename)
#             engine.runAndWait()
#             return filename
#         else:
#             print(f"TTS failed: {e}")
#             return None

# # ---------------- Main Ask ----------------
# def ask(question, lang="ta", use_tts=True, voice="female", similarity_threshold=0.68):
#     mode_used = None
#     answer = None

#     # 1. Try online cloud
#     if is_online():
#         trainer = CloudTrainer()
#         answer = trainer.train_and_answer(question, lang)
#         mode_used = "online"
#     else:
#         # 2. Try local model
#         try:
#             local = LocalTamilModel(model_path="models/ggml-gpt4all-l13b-snoozy.bin")
#             answer = local.ask(question)
#             mode_used = "offline-local"
#         except Exception as e:
#             print("Local model failed:", e)

#     # 3. If still nothing → try vector store
#     if not answer:
#         results = store.query(question, top_k=1)
#         if results and results[0]["score"] >= similarity_threshold:
#             answer = results[0]["metadata"]["answer"]
#             mode_used = "offline-retrieval"
#         else:
#             answer = ("இப்போது இணையமும் இல்லை, உள்ளூர் பதிலும் இல்லை." 
#                       if lang=="ta" else 
#                       "No internet and no offline answer available.")
#             mode_used = "offline-fallback"

#     # Save memory
#     combined = f"{question} ANSWER: {answer}"
#     meta = {"time": datetime.datetime.now().isoformat(), "question": question, "answer": answer, "lang": lang}
#     try:
#         store.add(combined, meta)
#     except Exception as e:
#         print("Vector store save failed:", e)

#     log_interaction(question, answer, lang, voice, mode_used)

#     # Generate audio if requested
#     audio = tts_save(answer, filename=f"data/answer_{lang}.mp3", lang=lang, voice=voice) if use_tts else None

#     return {
#         "mode": mode_used,
#         "answer": answer,
#         "audio": audio,
#         "online": (mode_used == "online")
#     }

import os
import json
import datetime
import pyttsx3
from local_model import LocalTamilModel

LOG_FILE = "data/qna_log.json"

_GLOBAL_CORE = None


class AITutorCore:
    """Main orchestrator for local-first tutoring with optional cloud fallback."""

    def __init__(self):
        self.local_ai = LocalTamilModel()
        self.tts_engine = None
        self.cloud_ai = None
        os.makedirs("data", exist_ok=True)

    def ask(
        self,
        question: str,
        lang: str = "ta",
        use_tts: bool = True,
        voice: str = "female",
        use_cloud: bool = False,
    ):
        """Answer using local model by default; cloud only when explicitly enabled."""
        mode = "offline-local"

        answer = None
        if use_cloud:
            try:
                from cloud_connector import CloudTrainer

                if self.cloud_ai is None:
                    self.cloud_ai = CloudTrainer()
                answer = self.cloud_ai.train_and_answer(question, lang)
                mode = "online-cloud"
            except Exception:
                answer = None

        if not answer:
            answer = self.local_ai.query(question, language=lang)
            if mode == "online-cloud":
                mode = "offline-local-fallback"

        self._save_log(question, answer, lang, mode)

        audio_file = None
        if use_tts:
            try:
                audio_file = self._save_tts_audio(answer, lang, voice)
            except Exception as e:
                print(f"[TTS Error] {e}")

        return {
            "mode": mode,
            "answer": answer,
            "audio": audio_file,
            "online": mode == "online-cloud",
        }

    def _save_tts_audio(self, text: str, lang: str, voice: str = "female"):
        if self.tts_engine is None:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty("rate", 165)

        voices = self.tts_engine.getProperty("voices")
        if voices:
            target_voice_id = None
            for v in voices:
                name = (getattr(v, "name", "") or "").lower()
                if voice == "female" and "female" in name:
                    target_voice_id = v.id
                    break
                if lang == "ta" and ("tamil" in name or "ta" in name):
                    target_voice_id = v.id
                    break
            if target_voice_id:
                self.tts_engine.setProperty("voice", target_voice_id)

        audio_path = os.path.join("data", f"answer_{lang}.mp3")
        self.tts_engine.save_to_file(text, audio_path)
        self.tts_engine.runAndWait()
        return audio_path if os.path.exists(audio_path) else None

    def _save_log(self, q, a, lang, mode):
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "question": q,
            "answer": a,
            "lang": lang,
            "mode": mode,
        }
        logs = []
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r", encoding="utf-8") as f:
                try:
                    logs = json.load(f)
                except Exception:
                    logs = []
        logs.append(entry)
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump(logs, f, indent=2, ensure_ascii=False)


def ask(question: str, lang: str = "ta"):
    """Functional facade used by FastAPI endpoint."""
    global _GLOBAL_CORE
    if _GLOBAL_CORE is None:
        _GLOBAL_CORE = AITutorCore()
    return _GLOBAL_CORE.ask(question=question, lang=lang, use_tts=False, use_cloud=False)