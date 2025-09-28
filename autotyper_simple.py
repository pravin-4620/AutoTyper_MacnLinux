import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import time
import pyautogui
import pyperclip
from datetime import datetime
import json
import os

class AutoTyperSimple:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AutoTyper - Simple Version")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        # Initialize variables
        self.typing_speed = tk.DoubleVar(value=0.05)
        self.delay_before_typing = tk.IntVar(value=3)
        self.is_typing = False
        self.typing_thread = None
        
        # Configure pyautogui
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.01
        
        # Create GUI
        self.create_gui()
        
        # Load settings
        self.load_settings()
    
    def create_gui(self):
        """Create the main GUI interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="AutoTyper - Simple Version", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Text input section
        text_frame = ttk.LabelFrame(main_frame, text="Text to Type", padding="10")
        text_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)
        
        # Text area with scrollbar
        text_container = ttk.Frame(text_frame)
        text_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        text_container.columnconfigure(0, weight=1)
        text_container.rowconfigure(0, weight=1)
        
        self.text_area = tk.Text(text_container, wrap=tk.WORD, height=10, font=("Consolas", 11))
        scrollbar = ttk.Scrollbar(text_container, orient=tk.VERTICAL, command=self.text_area.yview)
        self.text_area.configure(yscrollcommand=scrollbar.set)
        
        self.text_area.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # File operations frame
        file_frame = ttk.Frame(text_frame)
        file_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Button(file_frame, text="Load from File", command=self.load_file).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(file_frame, text="Save to File", command=self.save_file).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(file_frame, text="Paste from Clipboard", command=self.paste_from_clipboard).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(file_frame, text="Clear", command=self.clear_text).pack(side=tk.LEFT)
        
        # Settings frame
        settings_frame = ttk.LabelFrame(main_frame, text="Settings", padding="10")
        settings_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Typing speed
        ttk.Label(settings_frame, text="Typing Speed (seconds per character):").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        speed_frame = ttk.Frame(settings_frame)
        speed_frame.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        ttk.Scale(speed_frame, from_=0.01, to=1.0, variable=self.typing_speed, orient=tk.HORIZONTAL).pack(side=tk.LEFT, fill=tk.X, expand=True)
        speed_label = ttk.Label(speed_frame, text="")
        speed_label.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Update speed label
        def update_speed_label(*args):
            speed_label.config(text=f"{self.typing_speed.get():.3f}")
        self.typing_speed.trace('w', update_speed_label)
        update_speed_label()
        
        # Delay before typing
        ttk.Label(settings_frame, text="Delay before typing (seconds):").grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        ttk.Spinbox(settings_frame, from_=0, to=60, textvariable=self.delay_before_typing, width=10).grid(row=1, column=1, sticky=tk.W, pady=(0, 5))
        
        # Control buttons frame
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=3, column=0, columnspan=2, pady=(0, 10))
        
        self.start_button = ttk.Button(control_frame, text="Start Typing", command=self.start_typing)
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_button = ttk.Button(control_frame, text="Stop Typing", command=self.stop_typing, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(control_frame, text="Test Position", command=self.test_position).pack(side=tk.LEFT, padx=(0, 10))
        
        # Status frame
        status_frame = ttk.LabelFrame(main_frame, text="Status", padding="10")
        status_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        self.status_label = ttk.Label(status_frame, text="Ready to type", foreground="green")
        self.status_label.pack()
        
        # Progress bar
        self.progress = ttk.Progressbar(status_frame, mode='determinate')
        self.progress.pack(fill=tk.X, pady=(5, 0))
        
        # Instructions
        instructions = ttk.Label(status_frame, 
            text="Instructions: 1) Enter text above, 2) Position cursor where you want to type, 3) Click Start Typing",
            font=("Arial", 9), foreground="blue")
        instructions.pack(pady=(5, 0))
    
    def load_file(self):
        """Load text from a file"""
        file_path = filedialog.askopenfilename(
            title="Select text file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(1.0, content)
                self.update_status(f"Loaded file: {os.path.basename(file_path)}", "green")
            except Exception as e:
                messagebox.showerror("Error", f"Could not load file: {str(e)}")
    
    def save_file(self):
        """Save text to a file"""
        file_path = filedialog.asksaveasfilename(
            title="Save text file",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            try:
                content = self.text_area.get(1.0, tk.END)
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(content)
                self.update_status(f"Saved file: {os.path.basename(file_path)}", "green")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {str(e)}")
    
    def paste_from_clipboard(self):
        """Paste text from clipboard"""
        try:
            clipboard_content = pyperclip.paste()
            if clipboard_content:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(1.0, clipboard_content)
                self.update_status("Pasted from clipboard", "green")
            else:
                self.update_status("Clipboard is empty", "orange")
        except Exception as e:
            messagebox.showerror("Error", f"Could not paste from clipboard: {str(e)}")
    
    def clear_text(self):
        """Clear the text area"""
        self.text_area.delete(1.0, tk.END)
        self.update_status("Text cleared", "green")
    
    def test_position(self):
        """Test mouse position - shows current cursor position"""
        pos = pyautogui.position()
        messagebox.showinfo("Mouse Position", f"Current mouse position: X={pos.x}, Y={pos.y}\n\nMove your mouse cursor to where you want to type and click Start Typing.")
    
    def start_typing(self):
        """Start the typing process"""
        if self.is_typing:
            return
        
        text_to_type = self.text_area.get(1.0, tk.END).strip()
        if not text_to_type:
            messagebox.showwarning("Warning", "Please enter some text to type!")
            return
        
        self.is_typing = True
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        
        # Start typing in a separate thread
        self.typing_thread = threading.Thread(target=self._type_text, args=(text_to_type,), daemon=True)
        self.typing_thread.start()
    
    def _type_text(self, text):
        """Type the text with specified delay and speed"""
        try:
            delay = self.delay_before_typing.get()
            speed = self.typing_speed.get()
            total_chars = len(text)
            
            # Countdown before typing
            for i in range(delay, 0, -1):
                if not self.is_typing:
                    return
                self.update_status(f"Starting in {i} seconds... Position your cursor now!", "orange")
                time.sleep(1)
            
            self.update_status("Typing in progress...", "blue")
            self.progress['maximum'] = total_chars
            
            # Type each character
            for i, char in enumerate(text):
                if not self.is_typing:
                    break
                
                # Update progress
                self.progress['value'] = i + 1
                self.root.update_idletasks()
                
                # Type the character
                if char == '\n':
                    pyautogui.press('enter')
                else:
                    pyautogui.typewrite(char)
                
                # Wait according to speed setting
                time.sleep(speed)
            
            if self.is_typing:
                self.update_status("Typing completed successfully!", "green")
            else:
                self.update_status("Typing stopped by user", "orange")
                
        except Exception as e:
            self.update_status(f"Error during typing: {str(e)}", "red")
            messagebox.showerror("Error", f"An error occurred while typing: {str(e)}")
        finally:
            self.is_typing = False
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.progress['value'] = 0
    
    def stop_typing(self):
        """Stop the typing process"""
        self.is_typing = False
        self.update_status("Stopping...", "orange")
    
    def update_status(self, message, color="black"):
        """Update the status label"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.status_label.config(text=f"[{timestamp}] {message}", foreground=color)
        self.root.update_idletasks()
    
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists("autotyper_settings.json"):
                with open("autotyper_settings.json", "r") as f:
                    settings = json.load(f)
                    self.typing_speed.set(settings.get("typing_speed", 0.05))
                    self.delay_before_typing.set(settings.get("delay_before_typing", 3))
        except Exception as e:
            print(f"Could not load settings: {e}")
    
    def save_settings(self):
        """Save settings to file"""
        try:
            settings = {
                "typing_speed": self.typing_speed.get(),
                "delay_before_typing": self.delay_before_typing.get()
            }
            with open("autotyper_settings.json", "w") as f:
                json.dump(settings, f, indent=2)
        except Exception as e:
            print(f"Could not save settings: {e}")
    
    def on_closing(self):
        """Handle window closing"""
        self.is_typing = False
        self.save_settings()
        self.root.destroy()
    
    def run(self):
        """Start the application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.update_status("AutoTyper ready! Enter text and click Start Typing.", "green")
        self.root.mainloop()

if __name__ == "__main__":
    app = AutoTyperSimple()
    app.run()