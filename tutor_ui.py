import streamlit as st
from ai_tutor_core import AITutorCore
import os
import json
import speech_recognition as sr

# ------------------ Page Setup ------------------ #
st.set_page_config(
    page_title="📚 AI Tutor — Tamil + English",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🤖 AI Tutor — Hybrid Tamil + English")
st.markdown(
    "❓ Ask questions in **Tamil** or **English**.\n\n"
    "💡 Works fully **offline** with local model, "
    "and can optionally use cloud for improved answers."
)

# ------------------ Sidebar ------------------ #
st.sidebar.header("⚙ Settings")
lang = st.sidebar.radio("Select Language", ["Tamil (ta)", "English (en)"])
lang_code = "ta" if "Tamil" in lang else "en"

use_cloud = st.sidebar.checkbox("Use Cloud AI", value=False)
use_tts = st.sidebar.checkbox("Enable TTS (Voice)", value=True)
max_log = st.sidebar.slider("Show last N Q&A logs", 1, 20, 10)

# ------------------ Tutor Core ------------------ #
@st.cache_resource(show_spinner=False)
def get_core():
    return AITutorCore()

tutor = get_core()

# ------------------ Voice Recording ------------------ #
def record_voice(timeout=5):
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        st.info("🎤 Listening... Speak now")
        audio = recognizer.listen(source, phrase_time_limit=timeout)
    try:
        text = recognizer.recognize_google(audio, language="ta-IN" if lang_code=="ta" else "en-US")
        st.success(f"🎤 Recognized: {text}")
        return text
    except Exception as e:
        st.error(f"❌ Could not recognize speech: {e}")
        return None

# ------------------ Main Columns ------------------ #
col1, col2 = st.columns([2, 1])

with col1:
    question = st.text_area("📝 Type your question here:", height=150)

    if st.button("🎙 Speak Question"):
        voice_text = record_voice()
        if voice_text:
            question = voice_text
            st.session_state["voice_input"] = question

    if st.button("🚀 Ask AI"):
        user_question = st.session_state.get("voice_input", question)
        if user_question.strip():
            with st.spinner("🤔 Thinking..."):
                answer = tutor.ask(
                    user_question,
                    lang=lang_code,
                    use_tts=use_tts,
                    voice="female",
                    use_cloud=use_cloud,
                )

            answer_text = answer["answer"] if isinstance(answer, dict) else str(answer)
            answer_mode = answer.get("mode", "offline-local") if isinstance(answer, dict) else "offline-local"

            # Show answer
            st.markdown("### ✅ Answer:")
            st.markdown(f"<div style='font-size:16px'>{answer_text}</div>", unsafe_allow_html=True)
            st.caption(f"Mode: {answer_mode}")

            # Play audio if TTS generated mp3
            audio_file = answer.get("audio") if isinstance(answer, dict) else None
            if not audio_file:
                audio_file = f"data/answer_{lang_code}.mp3"
            if os.path.exists(audio_file):
                audio_bytes = open(audio_file, "rb").read()
                st.audio(audio_bytes, format="audio/mp3")
        else:
            st.warning("⚠ Please type or speak a question!")

with col2:
    st.subheader("📜 Recent Q&A Logs")
    log_file = "data/qna_log.json"
    if os.path.exists(log_file):
        with open(log_file, "r", encoding="utf-8") as f:
            logs = json.load(f)
        for entry in reversed(logs[-max_log:]):
            st.markdown(f"**Q:** {entry['question']}")
            st.markdown(f"**A:** {entry['answer']}")
            st.caption(f"🕒 {entry['timestamp']} ({entry['lang']})")
            st.markdown("---")
    else:
        st.info("No Q&A logs available yet.")

# ------------------ Optional: Clear Logs ------------------ #
if st.sidebar.button("🗑 Clear Logs"):
    if os.path.exists(log_file):
        os.remove(log_file)
    st.sidebar.success("Logs cleared!")
