# 🤖 Automation Bot

Python-based web automation using Playwright with AI-powered decision making.

## 🎯 Features

- ✅ **Core Bot** (`main_bot.py`) - Reliable Wikipedia search automation
- ✅ **REST API** (`bot_api.py`) - Flask API for remote automation
- ✅ **AI Bot** (`ai_bot_mcp.py`) - Gemini AI-powered dynamic automation

## 📦 Setup
```bash
# Create virtual environment
python -m venv .venv_clean
.venv_clean\Scripts\activate

# Install dependencies
pip install -r requirements.txt
playwright install chromium
```

## 🔑 Configuration

Create a `.env` file:
```
GEMINI_API_KEY=your_api_key_here
```

## 🚀 Usage

### Core Bot (Required)
```bash
python main_bot.py
```

### API Service (Optional Challenge 2)
```bash
# Terminal 1 - Start API
python bot_api.py

# Terminal 2 - Test
curl -X POST http://127.0.0.1:5000/run-bot
```

### AI Bot (Optional Challenge 1)
```bash
python ai_bot_mcp.py
```
Enter goal: `Search for Python on Wikipedia`

## 📁 Project Structure
```
├── main_bot.py          # Core automation
├── bot_api.py           # Flask REST API
├── ai_bot_mcp.py        # AI-powered bot
├── requirements.txt     # Dependencies
├── .env                 # API keys
└── README.md           # Documentation
```

## 🧪 Testing

All components tested and working:
- ✅ `main_bot.py` - Searches Wikipedia successfully
- ✅ `/run-bot` API endpoint - Returns JSON response
- ✅ `ai_bot_mcp.py` - AI makes decisions and completes tasks

## 👨‍💻 Author
Mrunali Katta