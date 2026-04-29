import logging
import argparse

from speech_to_text import capture_microphone_audio
from language_detection import detect_language
from response_generator import generate_response
from text_to_speech import speak_text


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] %(levelname)s: %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def run_session(fallback_text=None):
    print("Multilingual Speech Language Identification and Response System")
    print("Supported languages: Tamil(ta), English(en), Hindi(hi), French(fr)")

    if fallback_text is not None:
        user_text = fallback_text
        print(f"[DEBUG] Using fallback text input: {user_text}")
    else:
        try:
            user_text = capture_microphone_audio()
        except Exception as e:
            logging.error(f"Speech capture failed: {e}")
            print("Please try again.")
            return

    print(f"Recognized text: {user_text}")

    try:
        lang_code = detect_language(user_text)
        logging.info(f"Detected language code: {lang_code}")
        print(f"Detected language: {lang_code}")
    except Exception as e:
        logging.error(f"Language detection failed: {e}")
        print("Could not detect supported language. Supports: en, ta, hi, fr.")
        return

    try:
        response_text = generate_response(lang_code, user_text)
        print(f"Response: {response_text}")
    except Exception as e:
        logging.error(f"Response generation failed: {e}")
        print("Unable to generate response.")
        return

    try:
        speak_text(response_text, lang_code=lang_code)
        print("Spoken response delivered.")
    except Exception as e:
        logging.error(f"Text-to-speech failed: {e}")
        print("Could not play response audio.")


if __name__ == '__main__':
    setup_logging()

    parser = argparse.ArgumentParser(description='Run multilingual speech LID and response bot')
    parser.add_argument('--cycles', type=int, default=3,
                        help='Number of interaction cycles (default 3)')
    parser.add_argument('--text', type=str, default=None,
                        help='Use this text for one-shot input instead of microphone (debug mode)')
    parser.add_argument('--mock', action='store_true',
                        help='Use built-in sample text for debug mode (no mic needed)')
    args = parser.parse_args()

    fallback_text = None
    if args.text:
        fallback_text = args.text
    elif args.mock:
        fallback_text = "Bonjour, comment ça va ?"

    for i in range(args.cycles):
        print(f"\n=== Interaction {i + 1}/{args.cycles} ===")
        run_session(fallback_text=fallback_text)

