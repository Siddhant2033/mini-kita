import os
import pytesseract
from PIL import Image
from pdf2image import convert_from_path
import openai
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import shutil
import json
import uvicorn

# Path to Tesseract 
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Path to Poppler (PDF)
POPPLER_PATH = r'C:\poppler\bin'

# initialize
app = FastAPI(title="Mini Kita - Your First Loan Analyzer")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# OCR
def extract_text_from_file(file_path: str) -> str:
    """Convert PDF or image to text using Tesseract OCR."""
    all_text = []
    
    if file_path.lower().endswith('.pdf'):
        # Converting pdf to img
        try:
            images = convert_from_path(file_path, poppler_path=POPPLER_PATH)
            for img in images:
                text = pytesseract.image_to_string(img)
                all_text.append(text)
        except Exception as e:
            return f"PDF conversion error: {str(e)}"
    else:
        # img (jpg, png)
        try:
            img = Image.open(file_path)
            text = pytesseract.image_to_string(img)
            all_text.append(text)
        except Exception as e:
            return f"Image error: {str(e)}"
    
    return "\n".join(all_text)

# LLM extraction
def extract_financial_data(ocr_text: str) -> dict:
    """Send OCR text to GPT and get structured loan signals."""
    
    prompt = f"""
You are a loan underwriter. Extract from the bank statement below:
- current_balance (number, USD equivalent)
- total_income (number) - total income last 3 months
- total_expenses (number) - total expenses last 3 months
- flags (list of strings: e.g., "Negative cash flow", "Low average balance", "Large unknown deposit", "Many overdrafts")

Return ONLY valid JSON. Example:
{{"current_balance": 1520.50, "total_income": 4800, "total_expenses": 3200, "flags": ["Negative cash flow"]}}

Statement text:
{ocr_text[:3000]}
"""
    
    # get API
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"error": "OPENAI_API_KEY not set. Please set it first."}
    
    client = openai.OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    
    # Parsing JSON response
    try:
        result = json.loads(response.choices[0].message.content)
        return result
    except:
        return {"error": "Failed to parse LLM output", "raw": response.choices[0].message.content}

# Risk sign
def generate_risk_signal(extracted: dict) -> dict:
    """Convert extracted numbers into a loan decision."""
    
    # if extraction failed
    balance = extracted.get("current_balance", 0)
    income = extracted.get("total_income", 0)
    expenses = extracted.get("total_expenses", 0)
    flags = extracted.get("flags", [])
    
    cash_flow = income - expenses
    
    # Decision
    if cash_flow < 0:
        risk = "DECLINE"
        reason = "Negative cash flow over last 3 months"
    elif balance < 500:
        risk = "REFER"
        reason = "Low average balance, requires manual review"
    elif len(flags) > 1:
        risk = "REFER"
        reason = f"Multiple flags: {', '.join(flags)}"
    else:
        risk = "APPROVE"
        reason = "Positive cash flow and healthy balance"
    
    return {
        "risk_grade": risk,
        "reason": reason,
        "cash_flow": cash_flow,
        "flags_detected": flags
    }

# Api end 
@app.post("/analyze")
async def analyze_statement(file: UploadFile = File(...)):
    # 1. Save uploaded file
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # 2. OCR -> text
    try:
        raw_text = extract_text_from_file(file_path)
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": f"OCR failed: {str(e)}"})
    
    # 3. LLM extraction
    try:
        extracted = extract_financial_data(raw_text)
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": f"LLM extraction failed: {str(e)}"})
    
    # 4. Risk signal
    decision = generate_risk_signal(extracted)
    
    # 5. Return result
    return {
        "filename": file.filename,
        "extracted_data": extracted,
        "risk_assessment": decision
    }

@app.get("/")
def home():
    return {"message": "Mini Kita is running! Go to /docs to test the API"}

@app.get("/health")
def health():
    return {"status": "alive"}

# Run on localhost 
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)