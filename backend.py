# src/backend.py
from gtts import gTTS
from io import BytesIO

# -------------------------------
# MOCK REWRITE FUNCTION (Offline Tone Simulation)
# -------------------------------
def mock_rewrite(text: str, tone: str) -> str:
    """
    Rewrites text based on tone:
    - Neutral: keeps text as-is
    - Inspiring: adds motivational phrases
    - Suspenseful: adds dramatic suspense cues
    Works completely offline.
    """
    if not text:
        return ""
    
    lines = text.strip().split('. ')
    rewritten_lines = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if tone == "Neutral":
            rewritten_lines.append(line)
        elif tone == "Inspiring":
            rewritten_lines.append(f"{line}. Keep pushing forward!For every  challenge is an opportunity to shine!")
        elif tone == "Suspenseful":
            # Cut long lines for suspense, add ellipsis
            snippet = line
            if len(snippet) > 200:
                snippet = snippet[:200].rsplit('.', 1)[0] + '...'
            rewritten_lines.append(f"{snippet}... What happens next?Keep wondering what lies ahead…")
        else:
            rewritten_lines.append(line)

    return ' '.join(rewritten_lines)


# -------------------------------
# gTTS FUNCTION (Fallback TTS)
# -------------------------------
def synthesize_with_gtts(text: str, lang='en') -> bytes:
    """
    Convert text to speech using gTTS and return audio bytes.
    Can be used for AU accent or fallback voices.
    """
    tts = gTTS(text=text, lang=lang)
    buf = BytesIO()
    tts.write_to_fp(buf)
    buf.seek(0)
    return buf.read()


# -------------------------------
# FUTURE IBM STUBS
# -------------------------------
def ibm_rewrite_stub(text: str, tone: str) -> str:
    """Placeholder for IBM Watsonx rewrite."""
    raise NotImplementedError("Replace with Watsonx call when credentials are available.")


def ibm_tts_stub(text: str, voice: str) -> bytes:
    """Placeholder for IBM Watson Text-to-Speech."""
    raise NotImplementedError("Replace with IBM TTS call when credentials are available.")
