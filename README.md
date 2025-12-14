# Day 1: AI API Integration - First Steps

## 🎯 What I Built Today
- ✅ Successfully connected to OpenAI API
- ✅ Built an AI Text Improver tool
- ✅ Added error handling and cost tracking
- ✅ Learned prompt engineering basics

## 📁 Projects

### 1. Basic API Test
**File:** `test_openai.py`
- First successful OpenAI API call
- Tests connection and displays response
- Shows token usage and cost

### 2. API Parameters Experiments
**File:** `experiment_parameters.py`
- Tests different temperatures
- Tests different system prompts
- Tests different max_tokens
- Demonstrates how parameters affect AI behavior

### 3. AI Text Improver
**File:** `text_improver.py`
- Improves text grammar and clarity
- Supports 3 tones: professional, casual, friendly
- Interactive mode for user input
- Shows cost per improvement

### 4. AI Text Improver Pro
**File:** `text_improver_pro.py`
- Production version with error handling
- Automatic retry on failures
- Usage tracking and statistics
- Logs all API calls to file

## 🚀 Features
- Multiple tone options (professional, casual, friendly)
- Real-time cost tracking
- Usage logging to JSON file
- Error handling with automatic retries
- Interactive CLI interface
- Token and cost statistics

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.11 or higher
- OpenAI API key with free credits

### Installation
```cmd
# Clone or download this repository

# Install required packages
python -m pip install openai python-dotenv requests

# Create .env file in project root
# Add your OpenAI API key:
OPENAI_API_KEY=your-key-here
```

### Usage
```cmd
# Test basic API connection
python test_openai.py

# Run experiments
python experiment_parameters.py

# Use text improver
python text_improver.py

# Use pro version
python text_improver_pro.py
```

## 📊 What I Learned
- API authentication with environment variables
- Making API calls to OpenAI
- Prompt engineering fundamentals:
  - System prompts control behavior
  - Temperature controls creativity (0.0-2.0)
  - max_tokens controls response length
- Token counting and cost management
- Error handling and retry logic
- Logging usage for analysis

## 💡 Key Insights
- `gpt-4o-mini` is perfect for learning (cheap & fast)
- System prompts dramatically change AI behavior
- Temperature: 0.7 is good balance between creative and focused
- Always track costs when using paid APIs
- Error handling is essential for production apps

## 📈 API Usage
- Model: gpt-4o-mini
- Total API calls today: ~15-20
- Estimated cost: ~$0.10
- Remaining credit: ~$4.90

## 🎯 Tomorrow's Goal
Build an AI Email Responder that reads emails and generates draft responses!

---

**Day 1 Complete** ✅ | December 14, 2025  
**Total Time:** ~8-9 hours  
**Status:** First AI tool successfully built!