from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid
from backend.exporter import export_to_csv, export_to_json
from backend.ocr import extract_text
from backend.extractor import extract_entities
from backend.database import init_db, save_document
import csv
import io
from fastapi.responses import StreamingResponse
import sqlite3
from backend.classifier import classify_document_ml
from backend.classifier import classify_document

init_db()


app = FastAPI(title="Intelligent Document Processing System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def normalize_ocr_text(text: str) -> str:
    replacements = {
        "v1": "y",
        "1": "l",
        "D": "0",
        "O": "0",
        "Tota1": "Total",
        "Arnount": "Amount"
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text


@app.get("/")
def root():
    return {"message": "IDP API is running"}


@app.post("/process-document")
async def process_document(file: UploadFile = File(...)):
    try:
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # OCR
        ocr_result = extract_text(file_path)
        text = normalize_ocr_text(ocr_result["text"])
        confidence = ocr_result.get("confidence", 0.0)
        warning = ocr_result.get("warning")

        # Classification
        doc_type = classify_document_ml(text)

        # Extraction
        extracted_data = extract_entities(ocr_result["text"], doc_type)

        #Export
        save_document(doc_type, ocr_result["confidence"], extracted_data)


        return JSONResponse({
            "document_type": doc_type,
            "ocr_confidence": confidence,
            "warning": warning,
            "extracted_data": extracted_data
        })

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )
    
@app.post("/export")
def export_data(data: dict):
    uid = str(uuid.uuid4())
    csv_path = f"Outputs/{uid}.csv"
    json_path = f"Outputs/{uid}.json"

    export_to_csv(data, csv_path)
    export_to_json(data, json_path)

    return {
        "csv_file": csv_path,
        "json_file": json_path
    }

@app.get("/export-csv")
def export_csv():
    conn = sqlite3.connect("documents.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id, doc_type, confidence, extracted_data FROM documents")
    rows = cursor.fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    # Header
    writer.writerow(["ID", "Document Type", "Confidence", "Extracted Data"])

    # Data
    for row in rows:
        writer.writerow(row)

    output.seek(0)

    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=documents.csv"}
    )
