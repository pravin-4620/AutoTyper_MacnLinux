# AI Auto Answerer - Advanced Question Detection and Auto-Response System

An advanced AI-powered application that automatically detects questions on your screen and provides intelligent answers using OpenRouter API integration.

## 🚀 Features

### **Core Functionality**
- **Real-time Screen Monitoring**: Continuously monitors selected screen regions for questions
- **Advanced OCR Text Extraction**: Uses Tesseract OCR for accurate text recognition
- **AI-Powered Question Detection**: Intelligent pattern matching to identify questions
- **OpenRouter API Integration**: Supports multiple AI models (GPT-3.5/4, Claude, Gemini, etc.)
- **Automatic Answer Typing**: Integrates AutoTyper functionality for seamless response

### **Smart Features**
- **Region Selection**: Click-and-drag to select specific screen areas to monitor
- **Question Confidence Scoring**: Adjustable threshold for question detection accuracy
- **Multi-language OCR Support**: Supports multiple languages for text extraction
- **Activity Logging**: Complete log of all questions detected and answers generated

### **User Interface**
- **Tabbed Interface**: Main Control, Settings, and Activity Log tabs
- **Real-time Status Updates**: Live feedback on monitoring status
- **Manual Override**: Manually input questions and get answers
- **Copy/Paste Integration**: Easy copying of answers to clipboard

## 🔧 Installation

### **Prerequisites**
- Python 3.7 or higher
- OpenRouter API key (get from https://openrouter.ai)
- Tesseract OCR engine

### **Step 1: Install Tesseract OCR**

#### **macOS:**
```bash
brew install tesseract
```

#### **Windows:**
1. Download Tesseract installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install and add to PATH
3. Note the installation path (usually `C:\Program Files\Tesseract-OCR`)

#### **Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### **Step 2: Install Python Dependencies**
```bash
cd /Users/pravin/Documents/AutoTyper
pip3 install -r requirements_ai.txt
```

### **Step 3: Run the Application**
```bash
python3 ai_auto_answerer.py
```

## ⚙️ Configuration

### **1. OpenRouter API Setup**
1. Go to https://openrouter.ai and create an account
2. Generate an API key
3. In the app, go to **Settings** tab
4. Enter your API key in the "API Key" field
5. Select your preferred AI model

### **2. Screen Region Selection**
1. Click **"Select Screen Region"** in the main tab
2. Click and drag to select the area where questions appear
3. Or click **"Full Screen"** to monitor the entire screen

### **3. Fine-tune Settings**
- **Monitor Interval**: How often to check for new questions (1-60 seconds)
- **Question Confidence**: Threshold for question detection (0.1-1.0)
- **Typing Speed**: Speed for auto-typing answers
- **OCR Language**: Language for text recognition

## 📋 Usage Guide

### **Basic Usage**
1. **Start the application**
2. **Go to Settings** and configure your OpenRouter API key
3. **Select a screen region** to monitor
4. **Click "Start Monitoring"**
5. **Watch as questions are automatically detected and answered!**

### **Advanced Usage**

#### **Manual Questions**
- Click **"Manual Answer"** to input questions directly
- Great for testing or one-off questions

#### **Answer Management**
- **"Type Answer"**: Automatically types the current answer
- **"Copy Answer"**: Copies answer to clipboard
- **"Clear"**: Clears current question and answer

#### **Monitoring Control**
- **"Test Region"**: Preview text extraction from selected region
- **Monitor interval**: Adjust how frequently to check for questions
- **Auto-type toggle**: Enable/disable automatic answer typing

## 🔍 How It Works

### **1. Screen Capture**
```python
# Captures the selected screen region
screenshot = pyautogui.screenshot(region=self.selected_region)
```

### **2. Text Extraction (OCR)**
```python
# Uses Tesseract to extract text from image
extracted_text = pytesseract.image_to_string(screenshot, lang=self.ocr_language.get())
```

### **3. Question Detection**
```python
# Pattern matching for question identification
question_patterns = [
    r'\?',  # Question mark
    r'^(what|how|when|where|why|who|which|can|could|would|should)',
    r'^(explain|describe|define|calculate|solve)',
    # ... more patterns
]
```

### **4. AI Answer Generation**
```python
# OpenRouter API call
response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={"Authorization": f"Bearer {api_key}"},
    json={
        "model": selected_model,
        "messages": [{"role": "user", "content": question}]
    }
)
```

### **5. Automatic Typing**
```python
# Types answer character by character
for char in answer:
    pyautogui.typewrite(char)
    time.sleep(typing_speed)
```

## 🤖 Supported AI Models

- **OpenAI**: GPT-3.5-turbo, GPT-4
- **Anthropic**: Claude-3-Haiku, Claude-3-Sonnet
- **Google**: Gemini-Pro
- **Meta**: Llama-3-8B-Instruct
- **Mistral**: Mixtral-8x7B-Instruct

## 🌍 Supported Languages (OCR)

- English (`eng`)
- Spanish (`spa`)
- French (`fra`)
- German (`deu`)
- Chinese Simplified (`chi_sim`)
- Japanese (`jpn`)
- Korean (`kor`)

## 📝 Use Cases

### **Educational**
- **Online Quizzes**: Automatically answer quiz questions
- **Study Sessions**: Get instant explanations for homework questions
- **Language Learning**: Quick translations and explanations

### **Professional**
- **Customer Support**: Quick responses to common questions
- **Technical Documentation**: Instant answers to technical queries
- **Research**: Rapid information gathering

### **Development**
- **Code Reviews**: Automated explanations of code snippets
- **Documentation**: Quick answers about API usage
- **Debugging**: Explanations of error messages

## ⚠️ Important Notes

### **Ethical Usage**
- Use responsibly and in accordance with platform terms of service
- Don't use for cheating on exams or violating academic integrity
- Respect privacy and don't capture sensitive information

### **Privacy**
- Questions and answers are sent to OpenRouter/AI providers
- Consider using local AI models for sensitive content
- Monitor usage and costs on OpenRouter dashboard

### **Performance**
- OCR accuracy depends on text clarity and font size
- Larger screen regions may slow down processing
- Internet connection required for AI responses

## 🔧 Troubleshooting

### **Common Issues**

1. **"No text detected"**
   - Check screen region selection
   - Ensure text is clear and readable
   - Try different OCR language settings

2. **"API Error"**
   - Verify OpenRouter API key
   - Check internet connection
   - Ensure sufficient API credits

3. **Slow Performance**
   - Reduce monitoring frequency
   - Select smaller screen regions
   - Use faster AI models

4. **Tesseract Not Found**
   - Ensure Tesseract is properly installed
   - Add Tesseract to system PATH
   - Restart application after installation

## 📊 Activity Logging

The application maintains detailed logs of all activities:
- Questions detected
- Answers generated
- API calls made
- Errors encountered
- System status changes

Access logs in the **Activity Log** tab and save them for analysis.

## 🚀 Advanced Features

### **Batch Processing**
- Process multiple questions simultaneously
- Queue management for high-volume scenarios

### **Custom AI Prompts**
- Modify system prompts for specific use cases
- Create specialized answering behaviors

### **Integration Ready**
- Designed for integration with other applications
- API-style architecture for extensibility

---

**AI Auto Answerer** - Making AI assistance seamless and automatic! 🤖✨