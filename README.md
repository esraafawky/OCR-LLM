# 📄🔎🤖  OCR-LLM

Simple OCR → LLM pipeline that converts PDF pages to images, extracts text using EasyOCR, and summarizes/extracts key points with a Gemini LLM. 

**Features**
- Convert PDF pages to images (`pdf2image`)
- Extract text from images using (`easyocr`)
- Summarize and extract key points using Google Gemini (`google-genai`)

**Repository files**
- `App.py` — Streamlit web UI for uploading PDFs and viewing/downloading summaries.
- `EasyOCR.py` — Utilities for rendering PDFs to images and extracting text (OCR).
- `LLM.py` — It receives cleaned OCR text then performs summarization of the document content and extracts key information.
- `main.py` — Optional script entrypoint for batch or automated runs.

## How it works
1. User uploads a PDF via the Streamlit UI in `App.py`.
2. `pdf2image` renders pages to images (stored in memory or temp files).
3. `easyocr` extracts text from each page image and returns text lines.
4. All page text is concatenated and sent to the Gemini LLM via `LLM.py` for summarization and key-point extraction.
5. The app shows a Markdown preview and lets the user download the generated summary.

## Requirements
- Python 3.10+
- pip packages:
  - google-genai
  - python-dotenv
  - easyocr
  - pdf2image
  - numpy
  - pillow

Additional system dependency:
- Poppler (required by `pdf2image`), Install via your OS package manager.

## Setup
1. Create and activate a virtual environment:

```
python -m venv .venv
source .venv/bin/activate    # macOS / Linux
.venv\Scripts\activate     # Windows PowerShell
```

2. Install Python dependencies:

```
pip install google-genai python-dotenv easyocr pdf2image numpy pillow
```

3. Add your Gemini API key in a `.env` file at the project root:

```
GEMINI_API_KEY=your_api_key_here
```

## Notes
- `EasyOCR` is used with `reader = easyocr.Reader(['en'])` (English) in `EasyOCR.py`.
- `LLM.py` uses `google.genai` to call `gemini-2.5-flash`
"# OCR-LLM-" 
