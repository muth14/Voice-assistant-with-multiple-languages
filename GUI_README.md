# Multilingual NLP Assistant - GUI Guide

## 🚀 Quick Start

### Launch the Application

**Option 1: Interactive Menu**
```powershell
python launcher.py
```
Then select option 1 for GUI mode.

**Option 2: Direct GUI Launch**
```powershell
python gui.py
```

**Option 3: Using Launcher with Flag**
```powershell
python launcher.py --gui
```

---

## 📋 GUI Features Overview

### 🖥️ Main Interface Tab

#### **📝 Input Section**
- **Manual Input**: Type or paste text directly into the input box
- **🎤 Capture from Microphone**: Record audio in real-time
  - Click and speak clearly when prompted
  - Audio is automatically converted to text
  - Displays recognized text in the input field
- **🗑️ Clear Input**: Reset the input text area

#### **🔍 Language Detection Section**
- **🔍 Detect Language**: Analyze input text to identify the language
- **Status Display**: Shows detected language and code (e.g., "English (en)")
- **Supported Languages**:
  - 🇺🇸 English (en)
  - 🇮🇳 Tamil (ta)
  - 🇮🇳 Hindi (hi)
  - 🇫🇷 French (fr)

#### **🤖 Response Section**
- **🤖 Generate Response**: Create intelligent contextual responses
  - Requires detected language first
  - Generates multilingual responses
- **🔊 Speak Response**: Convert response to speech
  - Uses natural text-to-speech
  - Respects detected language
- **📋 Copy to Input**: Use current response as new input
- **🗑️ Clear Response**: Reset response area

#### **📊 Status Section**
- Real-time operation logs with timestamps
- Shows success/error messages for each operation
- Helps track process flow

---

### 📜 Conversation History Tab

#### Features:
- **Auto-save**: Automatically saves conversations (can be disabled in Settings)
- **Formatted Display**: Each entry shows:
  - Entry number and timestamp
  - Detected language
  - Original input text
  - Generated response
- **🔄 Refresh**: Reload history from disk
- **💾 Export as JSON**: Save history to an external JSON file
  - Timestamped filename
  - UTF-8 encoded for multilingual support
- **🗑️ Clear All History**: Remove entire conversation history

---

### ⚙️ Settings Tab

#### **History Management**
- **Auto-save Conversations**: Toggle to enable/disable automatic history saving
- Useful for privacy or testing without storing data

#### **Information Section**
- Quick reference for supported languages
- Feature list
- Keyboard shortcuts (planned)

---

## 🎯 Usage Workflow

### Standard Flow:
1. **Input Text**
   - Type directly or use 🎤 microphone capture
2. **Detect Language**
   - Click 🔍 to identify the language
3. **Generate Response**
   - Click 🤖 to create intelligent response
4. **Listen (Optional)**
   - Click 🔊 to hear the response
5. **Continue Conversation**
   - Click 📋 to use response as new input
   - Or type new text

### Example Interactions:
```
Input: "Bonjour, comment allez-vous?"
Detected: French (fr)
Response: [Generated French response]
Speak: [French audio response]
```

---

## 💾 Conversation History

### Auto-Save Feature:
- ✅ **Enabled by default** (Settings tab)
- Saves each conversation to `conversation_history.json`
- Includes: timestamp, language, input, response

### Manual Export:
- Go to **Conversation History** tab
- Click **💾 Export as JSON**
- Choose save location
- File format: `history_YYYYMMDD_HHMMSS.json`

### History File Format:
```json
[
  {
    "timestamp": "2026-04-27T14:30:00.000000",
    "input": "Your input text",
    "language": "en",
    "response": "Generated response"
  },
  ...
]
```

---

## 🛠️ Advanced Options

### CLI Mode:
```powershell
# Standard CLI with default 3 cycles
python launcher.py --cli

# Custom number of cycles
python launcher.py --cli --cycles 10

# Test with predefined text
python launcher.py --cli --test-text "Hello, how are you?"
```

### Troubleshooting:

#### **GUI Not Starting**
```powershell
# Verify tkinter is installed
python -c "import tkinter; print('Tkinter OK')"

# If missing, install via pip
pip install tk
```

#### **Microphone Issues**
- Check Windows sound settings
- Verify microphone is connected and enabled
- Test with built-in microphone first
- Check application has microphone permissions

#### **Language Detection Failed**
- Ensure text is at least a few words
- Text should be primarily in one language
- Supported languages: English, Tamil, Hindi, French only

#### **Text-to-Speech Not Working**
- Check internet connection (uses Google TTS)
- Verify speakers/headphones are connected
- Ensure audio output is enabled

---

## 📊 Performance Tips

1. **Faster Microphone Input**: Speak clearly and naturally
2. **Better Language Detection**: Use complete sentences
3. **Response Quality**: Longer, more specific inputs generate better responses
4. **History Management**: Export and clear history periodically for better UI performance

---

## 🔐 Privacy & Data

- **Local Storage**: Conversation history saved locally only (no cloud upload)
- **History Control**: 
  - Auto-save can be disabled in Settings
  - Clear history anytime from History tab
  - Manual deletion of `conversation_history.json` file
- **Audio Processing**: Speech-to-text uses Google API (internet required)

---

## 🎨 UI/UX Features

- **Modern Design**: Clean, professional interface
- **Responsive Layout**: Adapts to window resizing
- **Status Feedback**: Real-time operation indicators
- **Organized Tabs**: Separate concerns for main, history, and settings
- **Unicode Support**: Full support for multilingual text display
- **Scrollable Text Areas**: Handles long inputs and responses

---

## 📝 Keyboard Shortcuts (Future)

*Planned for future releases:*
- Alt+M: Microphone input
- Alt+D: Detect language
- Alt+G: Generate response
- Ctrl+L: Clear all
- Ctrl+S: Save/Export history

---

## 🐛 Known Limitations

1. **Language Detection**: Only works with English, Tamil, Hindi, French
2. **Microphone**: Requires working microphone and internet connection
3. **Text-to-Speech**: Depends on Google Translate API (needs internet)
4. **Response Quality**: Based on predefined responses in system

---

## 🚀 Future Enhancements

- [ ] Custom language support
- [ ] Local text-to-speech (offline)
- [ ] Theme customization (dark mode)
- [ ] Search history feature
- [ ] Keyboard shortcuts
- [ ] Chat-style UI option
- [ ] Custom response templates
- [ ] Multi-session support

---

## 📞 Support

For issues or feature requests, check the main README.md or contact the project maintainer.

---

**Enjoy your Multilingual NLP Assistant! 🌐**
