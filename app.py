# app.py
import streamlit as st
from io import BytesIO
from src.backend import mock_rewrite
import pyttsx3
from gtts import gTTS
import tempfile
import os

# ---------------------------
# Initialize Session History
# ---------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------------------
# Page Title
# ---------------------------
st.title("EchoVerse 🎤")
st.write("Enter text, choose a tone & voice, and hear your text spoken aloud!")

# ---------------------------
# File Upload or Text Input
# ---------------------------
uploaded_file = st.file_uploader("Or upload a .txt file", type="txt")
if uploaded_file is not None:
    content = uploaded_file.read().decode("utf-8")
    user_text = st.text_area("Uploaded text:", value=content, height=200)
else:
    user_text = st.text_area(
        "Enter your text here:",
        placeholder="Type something inspirational, neutral, or suspenseful..."
    )

# ---------------------------
# Tone Selector
# ---------------------------
tone = st.selectbox(
    "Select a tone:",
    ["Neutral", "Inspiring", "Suspenseful"]
)

# ---------------------------
# Voice Selector
# ---------------------------
voice = st.selectbox(
    "Select a voice:",
    ["Male (David)", "Female (Zira)", "Male (AU Accent)"]
)

# ---------------------------
# Helper: Convert text to speech with pyttsx3
# ---------------------------
def synthesize_with_pyttsx3(text, voice_name):
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")

    selected_voice = None
    if "David" in voice_name:
        selected_voice = next((v.id for v in voices if "David" in v.name), None)
        engine.setProperty("rate", 130)  # deeper male tone
    elif "Zira" in voice_name:
        selected_voice = next((v.id for v in voices if "Zira" in v.name), None)
        engine.setProperty("rate", 170)  # faster female tone

    if not selected_voice and voices:
        selected_voice = voices[0].id

    engine.setProperty("voice", selected_voice)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        temp_path = tmp.name
    engine.save_to_file(text, temp_path)
    engine.runAndWait()
    return temp_path

# ---------------------------
# Helper: Convert text to AU accent with gTTS
# ---------------------------
def synthesize_with_gtts(text):
    tts = gTTS(text, lang="en", tld="com.au")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        tts.save(tmp.name)
        return tmp.name

# ---------------------------
# Generate Button
# ---------------------------
if st.button("Generate"):
    if not user_text.strip():
        st.warning("Please enter some text or upload a file!")
    else:
        # Rewrite text
        rewritten = mock_rewrite(user_text, tone)
        st.subheader("Rewritten Text:")
        st.write(rewritten)

        # Generate audio
        if voice == "Male (AU Accent)":
            audio_path = synthesize_with_gtts(rewritten)
        else:
            audio_path = synthesize_with_pyttsx3(rewritten, voice)

        # ✅ Read into memory so Streamlit can play
        with open(audio_path, "rb") as f:
            audio_bytes = f.read()

        # Play audio
        st.audio(BytesIO(audio_bytes), format="audio/mp3")

        # Download option
        st.download_button("Download MP3", BytesIO(audio_bytes), file_name="narration.mp3")

        # ✅ Store in session history
        st.session_state.history.append({
            "tone": tone,
            "voice": voice,
            "original": user_text,
            "rewritten": rewritten,
            "audio": audio_bytes
        })

        # ✅ Cleanup
        os.remove(audio_path)

# ---------------------------
# Display Session History
# ---------------------------
if st.session_state.history:
    st.subheader("📜 Past Narrations")
    for i, entry in enumerate(reversed(st.session_state.history)):
        with st.expander(f"Narration {len(st.session_state.history) - i}"):
            st.write(f"**Tone:** {entry['tone']} | **Voice:** {entry['voice']}")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Original Text**")
                st.write(entry["original"])
            with col2:
                st.markdown("**Rewritten Text**")
                st.write(entry["rewritten"])
            st.audio(BytesIO(entry["audio"]), format="audio/mp3")
            st.download_button(
                label="Download MP3",
                data=BytesIO(entry["audio"]),
                file_name=f"narration_{len(st.session_state.history) - i}.mp3"
            )

# ---------------------------
# Optional: Clear History Button
# ---------------------------
if st.button("Clear History"):
    st.session_state.history = []
    st.success("Narration history cleared.")