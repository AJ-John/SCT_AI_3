# DocMind AI — Task 03

**AI-Powered Multimodal Document Extraction & Validation**

**Author:** Johnmark  
**Organization:** SkillCraft Technology  
**Track:** AI Engineering  
**Task:** 03

## Overview

DocMind AI is a document-intelligence application that extracts structured information from document images using a Groq vision model. It validates the extracted data using Pydantic and flags uncertain or inconsistent results for manual review.

## Features

- Upload invoice, receipt, handwritten-note, and diagram images.
- Extract structured information using a Groq vision model.
- Validate extracted data using Pydantic.
- Detect low-confidence and unreadable documents.
- Check invoice and receipt line-item total discrepancies.
- Display extracted information as structured JSON.
- Download validated JSON output.

## Technology Stack

- **Language:** Python
- **Frontend:** Streamlit
- **AI Model API:** Groq Vision API
- **Data Validation:** Pydantic
- **Environment Configuration:** python-dotenv

## Project Structure

```text
DocMind_AI/
│
├── app/
│   ├── main.py
│   └── schemas.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AJ-John/SCT_AI_3.git
cd SCT_AI_3
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_VISION_MODEL=your_active_vision_model_id
```

Use a currently available Groq vision model ID. Keep your actual API key private and never commit `.env` to GitHub.

## Run the Application

Start the Streamlit application:

```bash
streamlit run app/main.py
```

Upload a supported document image, click **Extract Information**, review the extracted data, and download the JSON result.

## Supported File Formats

- PNG
- JPG
- JPEG
- WEBP

**Note:** The current version processes image files. Direct PDF processing is not included.

## Validation and Review

DocMind AI uses Pydantic to validate the extracted document structure, including dates, currency codes, and line-item fields.

It also checks invoice and receipt line-item totals against the extracted document total. Low model-reported confidence or detected inconsistencies can flag a document for manual review.

The model-reported confidence score is not an independently calibrated accuracy measurement.

## Author

**Johnmark**

**SkillCraft Technology — AI Engineering Internship**
