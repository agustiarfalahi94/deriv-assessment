# Deriv Technical Assessment

## Overview
_To be filled in once the actual task is defined._

## Setup

### Prerequisites
- Python 3.x
- A Gemini API key from [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

### Create virtual environment and install dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Environment
Create a `.env` file in the project root (never commit this):
```
GEMINI_API_KEY=your_key_here
```

### Verify API connection
```bash
python test_gemini.py
```
Expected output: `Gemini API is working and ready.`

## How to Run
```bash
# TBD once task is defined
```

## Project Structure
```
├── test_gemini.py     # API connectivity check
├── requirements.txt   # Python dependencies
├── .env               # API key (gitignored)
├── .gitignore
└── README.md
```

## Approach
- What I understood the task to be asking: _TBD_
- Key assumptions made: _TBD_
- Why I chose this approach over alternatives: _TBD_

## Key Decisions & Tradeoffs
- **Python virtual environment:** Used `venv` to isolate dependencies from system Python (required on macOS with Homebrew Python).
- **google-genai over google-generativeai:** The older `google-generativeai` package is deprecated as of 2026; switched to the current `google-genai` SDK.
- **gemini-3.5-flash model:** Used as the default flagship Flash model (as of mid-2026); earlier models like `gemini-2.0-flash` and `gemini-1.5-flash` are restricted for new API keys.
- **Credentials via .env + python-dotenv:** Keeps the API key out of version control while remaining accessible to all scripts.

## What I'd Do With More Time
_To be filled in after solution is complete._

## AI Tools Used
- Claude Code (Anthropic) for implementation assistance — I directed the approach, decisions, and verified all outputs.
- Gemini API (`gemini-3.5-flash`) as the LLM backend for the actual solution.
