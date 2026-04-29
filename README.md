# Multilingual Speech Language Identification and Response System

A beginner-friendly Python AI project to capture real-time speech, detect the language (Tamil, English, Hindi, French), generate a response in the same language, and play the response back via text-to-speech.

## Features
- Real-time microphone input (ASR via `speech_recognition` + Google API)
- Language detection for 4 languages (`langdetect`)
- Predefined intelligent responses in each language
- Text-to-speech playback (`gTTS`, `playsound`)
- Modular code structure
- Logging of detected language and errors
- Optional path for custom FastText model training

## Project Structure
- `main.py` - entrypoint with CLI cycles
- `speech_to_text.py`
- `language_detection.py`
- `response_generator.py`
- `text_to_speech.py`
- `requirements.txt`
- `README.md`

## Installation
1. Clone/download this folder.
2. Create and activate your Python venv.
   ```powershell
   cd "c:\Users\DELL\Downloads\NLP Project"
   python -m venv venv
   .\venv\Scripts\Activate
   ```
3. Install requirements:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```
4. For better audio device support on Windows, you may need `portaudio` and/or `pyaudio`.

## Usage
Run the system with a number of cycles (default 3 interactions):
```bash
python main.py --cycles 5
```

Speak clearly when prompted. The system will:
1. Listen and convert to text.
2. Detect language.
3. Choose a response.
4. Speak the response.

## Sample test cases
1. English: "Hello, how are you?"
   - Language: `en`
   - Response: In English
2. Tamil: "எப்படி இருக்கிறீர்கள்?"
   - Language: `ta`
3. Hindi: "आप कैसे हैं?"
   - Language: `hi`
4. French: "Comment ça va?"
   - Language: `fr`

## Error Handling
- Unclear ASR: prompts to repeat
- Unsupported language: notifies supported set
- TTS failure: logs and continues

## Advanced option: Deep Learning language detection
1. Install fastText / gensim for custom training.
2. Create a dataset with each language line labeled as `__label__<lang> text`.
3. Train with FastText: `fasttext supervised -input train.txt -output model`.

### Example training pipeline
```python
# language_detection.py extension (optionally in separate file)
from gensim.models.fasttext import FastText

# Load your dataset and train
model = FastText(sentences, vector_size=100, window=5, min_count=2, epochs=10)
model.save('ft_lang_detect.model')
```

## Dataset suggestions
- Tamil: [OpenSLR Tamil dataset](https://openslr.org/)
- English: [LibriSpeech](https://www.openslr.org/12/)
- Hindi: [VoxForge Hindi](https://www.voxforge.org/)
- French: [Common Voice French](https://commonvoice.mozilla.org/)

## Bonus CLI/Logging
- `main.py` has logging with timestamp.
- Add GUI by integrating `tkinter` or `PySimpleGUI` as an exercise.

## Notes
- `speech_recognition` uses Google Web Speech API by default and may require internet.
- `gTTS` requires internet for synthesis.

## Contribution
- Swap out the canned responses for transformer model outputs in `response_generator.py` using `transformers`.
- Add a full `fasttext` training+inference utility function.
