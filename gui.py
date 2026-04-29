import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import logging
import json
import os
from datetime import datetime
from speech_to_text import capture_microphone_audio
from language_detection import detect_language
from response_generator import generate_response
from text_to_speech import speak_text


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)


class NLPApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🌐 Multilingual NLP Assistant")
        self.geometry("1000x750")
        self.resizable(True, True)
        
        # Configure style with better colors
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_custom_style()
        
        # Variables
        self.detected_language = tk.StringVar(value="Not detected")
        self.is_processing = False
        self.conversation_history = []
        self.current_response = ""
        
        # Language mapping
        self.language_names = {
            'en': 'English',
            'ta': 'Tamil',
            'hi': 'Hindi',
            'fr': 'French'
        }
        
        # History file
        self.history_file = "conversation_history.json"
        self.load_history()
        
        self.setup_ui()
        
    def configure_custom_style(self):
        """Configure custom ttk styles"""
        self.style.configure('Title.TLabel', font=("Helvetica", 16, "bold"), foreground="#2c3e50")
        self.style.configure('Header.TLabel', font=("Helvetica", 11, "bold"), foreground="#34495e")
        self.style.configure('Status.TLabel', font=("Helvetica", 9), foreground="#7f8c8d")
        self.style.configure('TButton', font=("Helvetica", 10))
        self.style.map('TButton',
                      foreground=[('pressed', 'white'), ('active', 'white')],
                      background=[('pressed', '#2980b9'), ('active', '#3498db')])
        
    def setup_ui(self):
        """Create the GUI layout"""
        
        # Main container with notebook (tabs)
        main_container = ttk.Frame(self)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_frame = ttk.Frame(main_container)
        title_frame.pack(fill=tk.X, padx=10, pady=10)
        
        title_label = ttk.Label(
            title_frame,
            text="🌐 Multilingual NLP Assistant",
            style='Title.TLabel'
        )
        title_label.pack()
        
        # Create notebook (tabs)
        notebook = ttk.Notebook(main_container)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Tab 1: Main Interface
        self.main_tab = ttk.Frame(notebook)
        notebook.add(self.main_tab, text="Main Interface")
        self.setup_main_tab()
        
        # Tab 2: History
        self.history_tab = ttk.Frame(notebook)
        notebook.add(self.history_tab, text="Conversation History")
        self.setup_history_tab()
        
        # Tab 3: Settings
        self.settings_tab = ttk.Frame(notebook)
        notebook.add(self.settings_tab, text="Settings")
        self.setup_settings_tab()
        
    def setup_main_tab(self):
        """Setup main interface tab"""
        main_pad = ttk.Frame(self.main_tab)
        main_pad.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Input Section
        input_frame = ttk.LabelFrame(main_pad, text="📝 Input", padding=10)
        input_frame.pack(fill=tk.X, pady=5)
        
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            height=4,
            width=80,
            wrap=tk.WORD,
            font=("Courier", 10)
        )
        self.input_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Input buttons
        input_button_frame = ttk.Frame(input_frame)
        input_button_frame.pack(fill=tk.X, pady=5)
        
        self.mic_button = ttk.Button(
            input_button_frame,
            text="🎤 Capture from Microphone",
            command=self.capture_audio
        )
        self.mic_button.pack(side=tk.LEFT, padx=5)
        
        clear_input_button = ttk.Button(
            input_button_frame,
            text="🗑️  Clear Input",
            command=lambda: self.input_text.delete("1.0", tk.END)
        )
        clear_input_button.pack(side=tk.LEFT, padx=5)
        
        # Language Detection Section
        detect_frame = ttk.LabelFrame(main_pad, text="🔍 Language Detection", padding=10)
        detect_frame.pack(fill=tk.X, pady=5)
        
        detect_button_frame = ttk.Frame(detect_frame)
        detect_button_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.detect_button = ttk.Button(
            detect_button_frame,
            text="🔍 Detect Language",
            command=self.detect_language
        )
        self.detect_button.pack(side=tk.LEFT, padx=5)
        
        # Language display with colored indicator
        language_display_frame = ttk.Frame(detect_frame)
        language_display_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(
            language_display_frame,
            text="Detected Language:",
            style='Header.TLabel'
        ).pack(side=tk.LEFT, padx=5)
        
        self.language_label = ttk.Label(
            language_display_frame,
            textvariable=self.detected_language,
            font=("Helvetica", 11, "bold"),
            foreground="#27ae60"
        )
        self.language_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(
            detect_frame,
            text="Supported: English • Tamil • Hindi • French",
            style='Status.TLabel'
        ).pack(fill=tk.X, padx=5)
        
        # Response Generation Section
        response_frame = ttk.LabelFrame(main_pad, text="🤖 Response", padding=10)
        response_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.response_text = scrolledtext.ScrolledText(
            response_frame,
            height=5,
            width=80,
            wrap=tk.WORD,
            font=("Courier", 10),
            state=tk.DISABLED
        )
        self.response_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Response buttons
        response_button_frame = ttk.Frame(response_frame)
        response_button_frame.pack(fill=tk.X, pady=5)
        
        self.generate_button = ttk.Button(
            response_button_frame,
            text="🤖 Generate Response",
            command=self.generate_response
        )
        self.generate_button.pack(side=tk.LEFT, padx=5)
        
        self.speak_button = ttk.Button(
            response_button_frame,
            text="🔊 Speak Response",
            command=self.speak_response,
            state=tk.DISABLED
        )
        self.speak_button.pack(side=tk.LEFT, padx=5)
        
        copy_button = ttk.Button(
            response_button_frame,
            text="📋 Copy to Input",
            command=self.copy_to_input
        )
        copy_button.pack(side=tk.LEFT, padx=5)
        
        clear_response_button = ttk.Button(
            response_button_frame,
            text="🗑️  Clear Response",
            command=lambda: self.update_response_text("")
        )
        clear_response_button.pack(side=tk.LEFT, padx=5)
        
        # Status Section
        status_frame = ttk.LabelFrame(main_pad, text="📊 Status", padding=10)
        status_frame.pack(fill=tk.X, pady=5)
        
        self.status_text = scrolledtext.ScrolledText(
            status_frame,
            height=2,
            width=80,
            wrap=tk.WORD,
            font=("Courier", 9),
            state=tk.DISABLED
        )
        self.status_text.pack(fill=tk.BOTH, expand=True)
        
        self.log("✓ Ready. Enter text or capture from microphone.")
        
    def setup_history_tab(self):
        """Setup conversation history tab"""
        history_pad = ttk.Frame(self.history_tab)
        history_pad.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # History display
        history_frame = ttk.LabelFrame(history_pad, text="📜 Conversation History", padding=10)
        history_frame.pack(fill=tk.BOTH, expand=True)
        
        self.history_text = scrolledtext.ScrolledText(
            history_frame,
            height=20,
            width=80,
            wrap=tk.WORD,
            font=("Courier", 9),
            state=tk.DISABLED
        )
        self.history_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # History buttons
        button_frame = ttk.Frame(history_frame)
        button_frame.pack(fill=tk.X, pady=5)
        
        refresh_button = ttk.Button(
            button_frame,
            text="🔄 Refresh",
            command=self.refresh_history_display
        )
        refresh_button.pack(side=tk.LEFT, padx=5)
        
        export_button = ttk.Button(
            button_frame,
            text="💾 Export as JSON",
            command=self.export_history
        )
        export_button.pack(side=tk.LEFT, padx=5)
        
        clear_history_button = ttk.Button(
            button_frame,
            text="🗑️  Clear All History",
            command=self.clear_history
        )
        clear_history_button.pack(side=tk.LEFT, padx=5)
        
        self.refresh_history_display()
        
    def setup_settings_tab(self):
        """Setup settings tab"""
        settings_pad = ttk.Frame(self.settings_tab)
        settings_pad.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Settings header
        ttk.Label(
            settings_pad,
            text="⚙️  Application Settings",
            style='Title.TLabel'
        ).pack(pady=10)
        
        # Auto-save history setting
        auto_save_frame = ttk.LabelFrame(settings_pad, text="History Management", padding=10)
        auto_save_frame.pack(fill=tk.X, pady=10)
        
        self.auto_save_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            auto_save_frame,
            text="Auto-save conversations to history",
            variable=self.auto_save_var
        ).pack(anchor=tk.W, pady=5)
        
        # Information section
        info_frame = ttk.LabelFrame(settings_pad, text="ℹ️  Information", padding=10)
        info_frame.pack(fill=tk.X, pady=10)
        
        info_text = """
Supported Languages:
• English (en)
• Tamil (ta)
• Hindi (hi)
• French (fr)

Features:
✓ Real-time speech-to-text recognition
✓ Automatic language detection
✓ Intelligent response generation
✓ Text-to-speech playback
✓ Conversation history tracking
✓ Export capabilities

Keyboard Tips:
• Alt+M: Microphone input
• Alt+D: Detect language
• Alt+G: Generate response
        """
        
        info_label = ttk.Label(
            info_frame,
            text=info_text,
            font=("Courier", 9),
            justify=tk.LEFT
        )
        info_label.pack(anchor=tk.W, pady=5)

        
    def log(self, message):
        """Add message to status log"""
        self.status_text.config(state=tk.NORMAL)
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.status_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.status_text.see(tk.END)
        self.status_text.config(state=tk.DISABLED)
        
    def capture_audio(self):
        """Capture audio from microphone in a separate thread"""
        if self.is_processing:
            messagebox.showwarning("Warning", "A process is already running!")
            return
        
        self.is_processing = True
        self.mic_button.config(state=tk.DISABLED)
        self.log("🎤 Listening... Please speak clearly.")
        
        thread = threading.Thread(target=self._capture_audio_thread)
        thread.daemon = True
        thread.start()
        
    def _capture_audio_thread(self):
        """Thread worker for capturing audio"""
        try:
            self.log("Processing audio...")
            user_text = capture_microphone_audio()
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", user_text)
            self.log(f"✓ Captured: {user_text[:50]}...")
        except OSError as e:
            self.log(f"✗ Microphone not available - use manual text input")
            messagebox.showwarning(
                "Microphone Unavailable",
                "PyAudio is not properly installed.\n\n"
                "✅ SOLUTION: Use manual text input instead!\n\n"
                "To fix microphone:\n"
                "1. Type text directly in the input box\n"
                "2. Or install PortAudio: https://www.portaudio.com/\n"
                "3. Then reinstall PyAudio\n\n"
                "For now, type your text manually and continue!"
            )
            self.mic_button.config(state=tk.DISABLED)
        except Exception as e:
            self.log(f"✗ Error: {str(e)}")
            messagebox.showerror("Error", f"Failed to capture audio:\n{str(e)}")
        finally:
            self.is_processing = False
            self.mic_button.config(state=tk.NORMAL)
            
    def detect_language(self):
        """Detect language from input text"""
        user_text = self.input_text.get("1.0", tk.END).strip()
        
        if not user_text:
            messagebox.showwarning("Warning", "Please enter text first!")
            return
        
        if self.is_processing:
            messagebox.showwarning("Warning", "A process is already running!")
            return
        
        self.is_processing = True
        self.detect_button.config(state=tk.DISABLED)
        self.log("🔍 Detecting language...")
        
        thread = threading.Thread(
            target=self._detect_language_thread,
            args=(user_text,)
        )
        thread.daemon = True
        thread.start()
        
    def _detect_language_thread(self, user_text):
        """Thread worker for language detection"""
        try:
            lang_code = detect_language(user_text)
            lang_name = self.language_names.get(lang_code, lang_code.upper())
            self.detected_language.set(f"{lang_name} ({lang_code})")
            self.log(f"✓ Language detected: {lang_name} ({lang_code})")
        except Exception as e:
            self.detected_language.set("Error")
            self.log(f"✗ Detection failed: {str(e)}")
            messagebox.showerror("Error", f"Language detection failed:\n{str(e)}")
        finally:
            self.is_processing = False
            self.detect_button.config(state=tk.NORMAL)
            
    def generate_response(self):
        """Generate response based on detected language and input"""
        user_text = self.input_text.get("1.0", tk.END).strip()
        
        if not user_text:
            messagebox.showwarning("Warning", "Please enter text first!")
            return
        
        detected = self.detected_language.get()
        if "Not detected" in detected or "Error" in detected:
            messagebox.showwarning("Warning", "Please detect language first!")
            return
        
        if self.is_processing:
            messagebox.showwarning("Warning", "A process is already running!")
            return
        
        # Extract language code
        lang_code = detected.split("(")[-1].rstrip(")")
        
        self.is_processing = True
        self.generate_button.config(state=tk.DISABLED)
        self.log("🤖 Generating response...")
        
        thread = threading.Thread(
            target=self._generate_response_thread,
            args=(lang_code, user_text)
        )
        thread.daemon = True
        thread.start()
        
    def _generate_response_thread(self, lang_code, user_text):
        """Thread worker for response generation"""
        try:
            response_text = generate_response(lang_code, user_text)
            self.current_response = response_text
            self.update_response_text(response_text)
            self.log(f"✓ Response generated successfully")
            self.speak_button.config(state=tk.NORMAL)
            
            # Save to history if auto-save enabled
            if self.auto_save_var.get():
                self.save_to_history(user_text, lang_code, response_text)
                
        except Exception as e:
            self.log(f"✗ Response generation failed: {str(e)}")
            messagebox.showerror("Error", f"Failed to generate response:\n{str(e)}")
        finally:
            self.is_processing = False
            self.generate_button.config(state=tk.NORMAL)
            
    def update_response_text(self, text):
        """Update response text area"""
        self.response_text.config(state=tk.NORMAL)
        self.response_text.delete("1.0", tk.END)
        self.response_text.insert("1.0", text)
        self.response_text.config(state=tk.DISABLED)
        
    def speak_response(self):
        """Speak the generated response"""
        response = self.response_text.get("1.0", tk.END).strip()
        
        if not response:
            messagebox.showwarning("Warning", "No response to speak!")
            return
        
        detected = self.detected_language.get()
        lang_code = detected.split("(")[-1].rstrip(")")
        
        if self.is_processing:
            messagebox.showwarning("Warning", "A process is already running!")
            return
        
        self.is_processing = True
        self.speak_button.config(state=tk.DISABLED)
        self.log("🔊 Speaking response...")
        
        thread = threading.Thread(
            target=self._speak_response_thread,
            args=(response, lang_code)
        )
        thread.daemon = True
        thread.start()
        
    def _speak_response_thread(self, response, lang_code):
        """Thread worker for text-to-speech"""
        try:
            speak_text(response, lang_code)
            self.log("✓ Response spoken successfully")
        except Exception as e:
            self.log(f"✗ Text-to-speech failed: {str(e)}")
            messagebox.showerror("Error", f"Failed to speak response:\n{str(e)}")
        finally:
            self.is_processing = False
            self.speak_button.config(state=tk.NORMAL)
            
    def copy_to_input(self):
        """Copy current response to input"""
        response = self.response_text.get("1.0", tk.END).strip()
        if response:
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", response)
            self.log("✓ Response copied to input")
            
    def save_to_history(self, input_text, lang_code, response):
        """Save conversation to history"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "input": input_text,
            "language": lang_code,
            "response": response
        }
        self.conversation_history.append(entry)
        self.save_history()
        
    def load_history(self):
        """Load conversation history from file"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.conversation_history = json.load(f)
            except Exception as e:
                logging.error(f"Failed to load history: {e}")
                self.conversation_history = []
        else:
            self.conversation_history = []
            
    def save_history(self):
        """Save conversation history to file"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logging.error(f"Failed to save history: {e}")
            
    def refresh_history_display(self):
        """Refresh history display"""
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete("1.0", tk.END)
        
        if not self.conversation_history:
            self.history_text.insert(tk.END, "No conversation history yet.\n\nStart a conversation and responses will be saved here.")
        else:
            for i, entry in enumerate(self.conversation_history, 1):
                timestamp = datetime.fromisoformat(entry['timestamp']).strftime("%Y-%m-%d %H:%M:%S")
                lang_name = self.language_names.get(entry['language'], entry['language'].upper())
                
                self.history_text.insert(tk.END, f"\n{'='*80}\n")
                self.history_text.insert(tk.END, f"Entry #{i} | {timestamp} | Language: {lang_name}\n")
                self.history_text.insert(tk.END, f"{'='*80}\n")
                self.history_text.insert(tk.END, f"INPUT:\n{entry['input']}\n\n")
                self.history_text.insert(tk.END, f"RESPONSE:\n{entry['response']}\n")
        
        self.history_text.config(state=tk.DISABLED)
        
    def export_history(self):
        """Export history to JSON file"""
        if not self.conversation_history:
            messagebox.showwarning("Warning", "No history to export!")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile=f"history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
                messagebox.showinfo("Success", f"History exported to:\n{file_path}")
                self.log(f"✓ History exported successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export history:\n{str(e)}")
                
    def clear_history(self):
        """Clear conversation history"""
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all history?"):
            self.conversation_history = []
            self.save_history()
            self.refresh_history_display()
            self.log("✓ History cleared")


def main():
    app = NLPApp()
    app.mainloop()


if __name__ == "__main__":
    main()
