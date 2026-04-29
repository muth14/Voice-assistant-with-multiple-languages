import speech_recognition as sr


def capture_microphone_audio(timeout=5, phrase_time_limit=10):
    """Capture audio from microphone and return the recognized text."""
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening... Please speak now.")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            try:
                audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            except sr.WaitTimeoutError:
                raise TimeoutError("No speech detected within timeout period.")

        try:
            text = recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError:
            raise ValueError("Could not understand audio. Please speak clearly.")
        except sr.RequestError as e:
            raise ConnectionError(f"ASR service error: {e}")
    except OSError as e:
        # PyAudio not properly installed
        raise OSError(
            "Microphone not available. PyAudio may not be installed properly.\n"
            "Please install it manually or use text input instead.\n"
            f"Details: {str(e)}"
        )
