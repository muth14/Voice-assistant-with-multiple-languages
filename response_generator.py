import random

RESPONSES = {
    'en': [
        "Hello! How can I help you today?",
        "I heard you clearly. What do you want to discuss?",
        "Sure, I can answer your question in English."
    ],
    'ta': [
        "வணக்கம்! நான் உங்களுக்கு எப்படி உதவலாம்னு சொல்லுங்க?",
        "நல்லா கேட்கப்பட்டு இருக்கு. என்ன தவிஞ்ச வேண்டுமேன்?",
        "தயவு செய்து உங்கள் கேள்வியை தமிழிலும் கேளுங்கள்."
    ],
    'hi': [
        "नमस्ते! मैं आपकी किस प्रकार मदद कर सकता हूँ?",
        "आपकी आवाज़ बिलकुल साफ़ सुनाई दी।",
        "ज़रूर, मैं हिंदी में जवाब दूँगा।"
    ],
    'fr': [
        "Bonjour! Comment puis-je vous aider aujourd'hui?",
        "Je vous ai bien entendu. De quoi avez-vous besoin?",
        "D'accord, je vais répondre en français."
    ]
}


def generate_response(lang_code, user_text):
    """Return a canned response in the detected language."""
    if lang_code not in RESPONSES:
        raise ValueError(f"Unsupported language code {lang_code} for response generation.")

    # Simple intelligent approach: echo plus random friendly phrase
    base_phrases = RESPONSES[lang_code]
    reply = random.choice(base_phrases)

    if lang_code == 'en':
        return f"You said: '{user_text}'. {reply}"
    elif lang_code == 'ta':
        return f"நீங்கள் சொன்னது: '{user_text}'. {reply}"
    elif lang_code == 'hi':
        return f"आपने कहा: '{user_text}'. {reply}"
    elif lang_code == 'fr':
        return f"Vous avez dit: '{user_text}'. {reply}"

    return reply
