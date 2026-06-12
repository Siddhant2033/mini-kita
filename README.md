Here’s your full README content with proper Markdown formatting preserved — you can copy this directly into your README.md file:

# Mini Kita — AI-Native Loan Underwriting MVP

Mini Kita is an AI-powered underwriting and financial document analysis system inspired by modern fintech infrastructure platforms like Kita.

The system processes uploaded financial documents such as bank statements and extracts underwriting signals using OCR + LLM pipelines to generate risk insights and loan recommendations.

This project is designed as a learning-focused MVP for:

* **AI document intelligence**
* **Underwriting workflows**
* **OCR systems**
* **Financial analysis pipelines**
* **Backend API engineering**

---

# System Architecture

```text
                    ┌────────────────────┐
                    │     User Upload    │
                    │  PDF / Image File  │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │   FastAPI Backend  │
                    │    Upload Layer    │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │  File Persistence  │
                    │  uploads/ storage  │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ OCR Pipeline       │
                    │ Tesseract +        │
                    │ pdf2image          │
                    └─────────┬──────────┘
                              ▼
                    ┌────────────────────┐
                    │ Raw Text Extraction│
                    │ Financial Text OCR │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ LLM Analysis Layer │
                    │ OpenAI GPT         │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ Structured JSON    │
                    │ Financial Signals  │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ Risk Engine        │
                    │ Rule-Based Scoring │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ Underwriting       │
                    │ Decision Output    │
                    └────────────────────┘

End-to-End Pipeline

Stage 1 — File Upload Pipeline

The user uploads:

PDF bank statement

PNG/JPG financial document

FastAPI receives the file using multipart upload.

Endpoint

POST /analyze

Stage 2 — File Storage Pipeline

Uploaded documents are saved locally inside:

uploads/

Purpose:

temporary persistence

OCR processing

debugging

reproducibility

Stage 3 — OCR Pipeline

The OCR layer converts documents into machine-readable text.

PDF Flow

PDF
 ↓
pdf2image
 ↓
Page Images
 ↓
Tesseract OCR
 ↓
Extracted Text

Image Flow

JPG / PNG
 ↓
Pillow (PIL)
 ↓
Tesseract OCR
 ↓
Extracted Text

Technologies

pytesseract

Tesseract OCR

pdf2image

Pillow (PIL)

Poppler

OCR Pipeline Architecture

Scanned Document
        ↓
Image Preprocessing
        ↓
OCR Engine
        ↓
Character Recognition
        ↓
Raw Financial Text

Stage 4 — LLM Financial Extraction Pipeline

The extracted OCR text is passed into an OpenAI model.

The LLM acts as:

financial parser

underwriting analyst

signal extractor

The model extracts:

balances

income

expenses

underwriting flags

LLM Prompting Pipeline

OCR Text
    ↓
Prompt Engineering
    ↓
GPT Analysis
    ↓
Structured JSON

Example Extracted JSON

{
  "current_balance": 2500,
  "total_income": 5200,
  "total_expenses": 3400,
  "flags": [
    "Large cash withdrawal",
    "Low balance week"
  ]
}

Stage 5 — Risk Engine Pipeline

The extracted financial signals are processed using deterministic underwriting logic.

Purpose:

avoid hallucinated AI decisions

keep risk decisions explainable

maintain deterministic outputs

Risk Engine Logic

Financial Metrics
        ↓
Rule-Based Evaluation
        ↓
Risk Classification

Example Rules

if cash_flow < 0:
    DECLINE

elif balance < 500:
    REFER

elif len(flags) > 1:
    REFER

else:
    APPROVE

Stage 6 — Underwriting Decision Pipeline

The final response combines:

extracted data

financial analysis

underwriting recommendation

Full Decision Flow

Document
   ↓
OCR
   ↓
LLM Extraction
   ↓
Financial Signals
   ↓
Risk Engine
   ↓
Decision
```

# Tech Stack

## Backend
- Python  
- FastAPI  
- Uvicorn  

## OCR
- Tesseract OCR  
- pytesseract  
- pdf2image  
- Pillow  

## AI
- OpenAI GPT  

## Infrastructure
- Local Storage  
- JSON APIs  

---

# Project Structure

```text
mini-kita/

│
├── main.py
├── uploads/
├── logs/
├── requirements.txt
├── README.md
└── .env
```
Installation

Clone Repository
```
git clone https://github.com/yourusername/mini-kita.git
cd mini-kita
```
Create Virtual Environment
```
python -m venv venv
```
Activate

Windows
```
venv\Scripts\activate
```
Mac/Linux
```
source venv/bin/activate
```
Install Dependencies
```
pip install fastapi uvicorn openai pytesseract pillow pdf2image python-multipart python-dotenv
```
External Dependencies

Tesseract OCR

Download: Tesseract OCR

Expected path:
```
C:\Program Files\Tesseract-OCR\tesseract.exe
```
Poppler

Download: Poppler for Windows

Expected path:
```
C:\poppler\bin
```
Environment Variables
```
Create .env file:
```
OPENAI_API_KEY=your_api_key_here

Running The Server
```
uvicorn main:app --reload
```
Server URL:
```
http://127.0.0.1:8000
```
Swagger API Docs
```
http://127.0.0.1:8000/docs
```
API Endpoints

Health Check

GET /health

Analyze Statement

POST /analyze

Uploads:

PDF

PNG

JPG

Returns:

extracted financial data

risk assessment

underwriting decision

Example Response
```
{
  "filename": "statement.pdf",
  "extracted_data": {
    "current_balance": 3000,
    "total_income": 7000,
    "total_expenses": 4500,
    "flags": [
      "Large unknown deposit"
    ]
  },
  "risk_assessment": {
    "risk_grade": "APPROVE",
    "reason": "Positive cash flow and healthy balance",
    "cash_flow": 2500,
    "flags_detected": [
      "Large unknown deposit"
    ]
  }
}
```
## **Future Improvements**

## AI Improvements

GPT-4o Vision

Gemini Vision

Claude Vision

Structured outputs

Underwriting Improvements

Transaction-level extraction

Fraud detection

Overdraft analysis

Spending categorization

Cash flow forecasting

## Infrastructure Improvements

PostgreSQL

Redis queues

Background workers

Docker deployment

AWS/S3 integration

## Product Improvements

Frontend dashboard

Authentication

Multi-user support

Real-time status updates

Batch processing

## Production Architecture (Future)
```
Frontend
   ↓
API Gateway
   ↓
FastAPI Services
   ↓
Task Queue
   ↓
OCR Workers
   ↓
LLM Extraction
   ↓
Risk Engine

   ↓
PostgreSQL
   ↓
Analytics Dashboard


---
```
