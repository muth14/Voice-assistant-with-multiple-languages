import os
import tempfile
from gtts import gTTS
from playsound import playsound


def speak_text(text, lang_code='en'):
    """Convert text to speech and play it."""
    if not text or not text.strip():
        raise ValueError("No text provided for TTS.")

    supported = {'en': 'en', 'ta': 'ta', 'hi': 'hi', 'fr': 'fr'}

    if lang_code not in supported:
        raise ValueError(f"TTS language '{lang_code}' not supported.")

    tts = gTTS(text=text, lang=supported[lang_code])

    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_audio:
        filename = temp_audio.name

    tts.save(filename)
    try:
        playsound(filename)
    except Exception as e:
        raise RuntimeError(f"Failed to play audio: {e}")
    finally:
        if os.path.exists(filename):
            os.remove(filename)
