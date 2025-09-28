# AutoTyper - Advanced Text Automation Tool

> **Cross-Platform Support**: This AutoTyper is particularly developed for Mac and Linux users, with full Windows compatibility.

A powerful Python-based autotyper application with a modern GUI interface that allows you to automatically type text with customizable speed and timing controls.

## Available Versions

### 🔥 **AutoTyper Simple** (`autotyper_simple.py`) - **RECOMMENDED**
- **No administrator privileges required**
- Easy to run on any system
- All core features included
- Perfect for most users

### ⚡ **AutoTyper Advanced** (`autotyper.py`)
- Includes global hotkeys (requires admin privileges on macOS/Windows)
- More advanced features
- May require additional setup

## Quick Start (Simple Version)

1. **Install dependencies:**
   ```bash
   pip3 install pyautogui pyperclip
   ```

2. **Run the application:**
   ```bash
   python3 autotyper_simple.py
   ```

## Features

- **User-Friendly GUI**: Clean and intuitive interface built with Tkinter
- **Customizable Typing Speed**: Adjust the delay between characters (0.01 to 1.0 seconds)
- **Delay Before Typing**: Set a countdown timer before typing starts (0-60 seconds)
- **Global Hotkeys**: Control typing from anywhere on your system
- **File Operations**: Load text from files or save your text for later use
- **Clipboard Integration**: Paste text directly from your clipboard
- **Progress Tracking**: Visual progress bar and status updates
- **Emergency Stop**: Quickly stop typing with the ESC key
- **Settings Persistence**: Your preferences are automatically saved

## Global Hotkeys

- `Ctrl + Shift + T`: Start typing
- `Ctrl + Shift + S`: Stop typing
- `ESC`: Emergency stop

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

### Setup

1. **Clone or download the project:**
   ```bash
   git clone <repository-url>
   cd AutoTyper
   ```

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install pyautogui keyboard pyperclip
   ```

3. **Run the application:**
   ```bash
   python autotyper.py
   ```

## Usage

### Basic Usage

1. **Launch the application** by running `python autotyper.py`
2. **Enter your text** in the text area (or load from file/clipboard)
3. **Adjust settings** like typing speed and delay
4. **Position your cursor** where you want the text to be typed
5. **Click "Start Typing"** or use `Ctrl + Shift + T`
6. **Wait for the countdown** and watch your text being typed automatically

### Advanced Features

#### Loading Text from Files
- Click "Load from File" to import text from any .txt file
- Supports UTF-8 encoding for international characters

#### Clipboard Integration
- Click "Paste from Clipboard" to quickly import copied text
- Useful for typing content from other applications

#### Speed Control
- Use the slider to adjust typing speed
- Range: 0.01 seconds (very fast) to 1.0 seconds (slow) per character

#### Delay Timer
- Set a delay before typing starts (0-60 seconds)
- Gives you time to position your cursor or switch applications

#### Global Hotkeys
- Enable/disable global hotkeys in settings
- Control the autotyper from any application
- Emergency stop with ESC key for safety

### Settings

All your settings are automatically saved to `autotyper_settings.json` and restored when you restart the application:

- Typing speed preference
- Delay before typing
- Hotkey enable/disable state

## Safety Features

- **Failsafe**: Move mouse to top-left corner to emergency stop
- **Emergency Stop**: Press ESC key to immediately stop typing
- **Progress Tracking**: Visual feedback shows typing progress
- **Status Updates**: Real-time status messages with timestamps

## Troubleshooting

### Common Issues

1. **Permissions Error (macOS)**
   - Go to System Preferences > Security & Privacy > Privacy
   - Add Terminal (or your Python IDE) to "Accessibility" and "Input Monitoring"

2. **Hotkeys Not Working**
   - Try running as administrator (Windows) or with sudo (Linux/macOS)
   - Check if other applications are using the same hotkey combinations

3. **Typing Too Fast/Slow**
   - Adjust the typing speed slider
   - Remember: lower values = faster typing

4. **Application Won't Start**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version: `python --version` (should be 3.6+)

### Error Messages

- **"Please enter some text to type!"**: The text area is empty
- **"Could not load file"**: File format or encoding issue
- **"Could not paste from clipboard"**: Clipboard access error

## Development

### Project Structure
```
AutoTyper/
├── autotyper.py          # Main application file
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── autotyper_settings.json  # Settings file (created automatically)
```

### Dependencies

- **pyautogui**: Handles automated typing and mouse control
- **keyboard**: Provides global hotkey functionality
- **pyperclip**: Manages clipboard operations
- **tkinter**: Built-in Python GUI framework (no installation needed)

### Contributing

Feel free to submit issues, feature requests, or pull requests to improve the AutoTyper!

## License

This project is open source and available under the [MIT License](LICENSE).

## Disclaimer

This tool is intended for legitimate automation purposes. Please use responsibly and in accordance with your local laws and the terms of service of applications you're using it with.

---

**AutoTyper** - Making text automation simple and efficient! 🚀
