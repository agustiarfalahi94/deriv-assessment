# Deriv Technical Assessment

## Deliverable
**[View the Response Pack (PDF)](response_pack.pdf)** — the main submission document.
Also available as [response_pack.md](response_pack.md) for plain-text reading on GitHub.

---

## Overview
A payments-analytics judgment exercise. A new payment routing change went live for card transactions in UAE & KSA over the weekend; Finance, Risk & Fraud, and Customer Support each escalated a concern. This repo contains the analytical response pack (`response_pack.md`) prepared for a cross-functional review — incident triage, a prioritised action plan, customer-communication recommendations, and a decision memo — all reasoned from four sample tables (payment attempts, ledger entries, a chargeback watchlist, and support tickets).

**Note:** This is a business-judgment deliverable, not a coding task. The Gemini API setup below was prepared as a working AI tool; the core artifact is the written analysis.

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
The deliverable is the written analysis in `response_pack.md`. To generate the print-ready PDF:
```bash
python build_pdf.py        # writes response_pack.html
open response_pack.html    # then Cmd+P -> Save as PDF
```

## Project Structure
```
├── response_pack.md   # Main deliverable: the analytical response pack
├── response_pack.html # Print-ready render (generated)
├── build_pdf.py       # Converts the Markdown to styled HTML for PDF export
├── test_gemini.py     # API connectivity check
├── requirements.txt   # Python dependencies
├── .env               # API key (gitignored)
├── .gitignore
└── README.md
```

## Approach
- **Task:** Prepare a practical, stakeholder-ready response pack diagnosing what went wrong after a payments routing change, and recommend concrete actions before a cross-functional review.
- **Method:** Joined the four sample tables to find corroborated signals — the strongest findings appear across payment attempts, the ledger, the watchlist, AND support tickets simultaneously.
- **Key read:** The signal concentrates on three customers (C105 double charge, C104 approved-but-unsettled $399, C102 benign retry). Reconciliation is largely intact, and the rising-chargeback fear is more likely operational/self-inflicted than third-party fraud (the flagged stolen-card account never transacted successfully).

## Key Decisions & Tradeoffs
- **Python virtual environment:** Used `venv` to isolate dependencies from system Python (required on macOS with Homebrew Python).
- **google-genai over google-generativeai:** The older `google-generativeai` package is deprecated as of 2026; switched to the current `google-genai` SDK.
- **gemini-3.5-flash model:** Used as the default flagship Flash model (as of mid-2026); earlier models like `gemini-2.0-flash` and `gemini-1.5-flash` are restricted for new API keys.
- **Credentials via .env + python-dotenv:** Keeps the API key out of version control while remaining accessible to all scripts.

## What I'd Do With More Time
- Run the full-population reconciliation query to size how many customers and how much revenue were affected beyond the 3-customer sample
- Build the three monitoring alerts proposed in Section 5 as actual SQL/BI definitions ready to deploy
- Validate the "pending" settlement SLA to confirm whether C104's stuck $399 is truly abnormal or just slow
- Produce a route_version approval-rate comparison (new vs old) on the full weekend dataset to sharpen the rollout recommendation

## AI Tools Used
- Claude Code (Anthropic) — used to structure the document, pressure-test reasoning, and draft the written sections. All judgment calls (the two top issues, priority ordering, customer selection, rollback stance) were directed and decided by me.
