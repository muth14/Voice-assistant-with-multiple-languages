from langdetect import detect, DetectorFactory, LangDetectException, detect_langs
import logging

# fix seed for consistent results
DetectorFactory.seed = 0

SUPPORTED_LANGUAGES = {
    'en': 'English',
    'ta': 'Tamil',
    'hi': 'Hindi',
    'fr': 'French'
}


def detect_language(text):
    """Detect language for the given text; fallback if detection is unsupported."""
    if not text or not text.strip():
        raise ValueError("Text is empty; cannot detect language.")

    try:
        # Get probabilities for all detected languages
        lang_probs = detect_langs(text)
        logging.info(f"langdetect probabilities: {[(lp.lang, lp.prob) for lp in lang_probs]}")
        
        # Find the best supported language from detected languages
        for lang_prob in lang_probs:
            if lang_prob.lang in SUPPORTED_LANGUAGES:
                logging.info(f"Selected supported language: {lang_prob.lang} (confidence: {lang_prob.prob:.2f})")
                return lang_prob.lang
        
        # If no supported language found, raise error with available options
        detected_langs = [lp.lang for lp in lang_probs]
        raise ValueError(f"Detected language(s) {detected_langs} not supported. Supported: {list(SUPPORTED_LANGUAGES.keys())}")

    except LangDetectException as e:
        raise ValueError(f"Language detection failed: {e}")


def train_custom_fasttext_model(training_file_path, output_model_path):
    """Optional flow: train a custom FastText language model for better performance."""
    from gensim.models.fasttext import FastText
    raise NotImplementedError("Provide a custom dataset and training invocations for FastText model setup.")

