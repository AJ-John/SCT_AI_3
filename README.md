# DocMind AI — Task 03

A small document-intelligence app that reads document images, extracts structured information with a vision model, validates the result using Pydantic, and flags uncertain results.

## Features
- Upload invoice, receipt, handwritten-note, or diagram images.
- Extract structured fields using a Groq vision model.
- Validate the response with Pydantic.
- Flag low-confidence or unreadable results.
- View and download validated JSON.

## Setup (Windows)

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env
```

Add your Groq API key and an active vision model ID to `.env`.

Run:

```bash
streamlit run app/main.py
```

## Note
This simple version accepts image files (PNG, JPG, JPEG, WEBP). PDF support can be added if needed, but is not required for the first working version. Model availability can change, so set the currently active vision model in `.env`.
