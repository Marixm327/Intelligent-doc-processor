**""Intelligent Document Processing System""**



\#Overview

This project implements an Intelligent Document Processing (IDP) system that extracts structured information from images and PDF documents. The system supports printed and handwritten documents, multilingual OCR (English and Hindi), ML-based document classification, entity extraction, database persistence, and CSV export via a web interface.



\#Features

* OCR for images and PDFs using EasyOCR
* Supports printed and handwritten documents
* Multilingual OCR (English \& Hindi)
* Machine Learning–based document classification (Scikit-learn)
* Rule-based + fuzzy NLP entity extraction
* OCR confidence scoring and error handling
* SQLite database persistence
* CSV export of extracted results
* REST API using FastAPI
* Simple web interface for uploads and results



\#Technology Stack

1. Backend: Python, FastAPI
2. OCR: EasyOCR
3. Image Processing: OpenCV
4. Machine Learning: Scikit-learn (Naive Bayes text classifier)
5. NLP: Rule-based + fuzzy matching (RapidFuzz)
6. Database: SQLite
7. Frontend: HTML, CSS, JavaScript



\#Architecture \& Workflow

1. User uploads an image or PDF
2. OCR extracts raw text from the document
3. Text is normalized and OCR confidence is computed
4. ML classifier predicts document type
5. Entities are extracted based on document type
6. Results are stored in SQLite
7. Extracted data can be exported as CSV



\#Running the Project

**Backend**

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

uvicorn backend.main:app --reload



Backend runs at: http://127.0.0.1:8000



**Frontend**

frontend/index.html



**CSV Support**

Processed document data is stored in SQLite and can be exported using the Export Results as CSV button in the web interface.



**Notes on Accuracy**

OCR accuracy depends on image quality and handwriting clarity. Low-confidence OCR outputs are flagged with warnings to ensure reliability.

---

### Demo Screenshots

#### Document Upload and Processing
![Upload UI](screenshots/01_upload_ui.png)

#### Extraction Results
![Extraction Result](screenshots/02_extraction_result.png)

#### CSV Export
![CSV Export](screenshots/03_csv_export.png)

#### Database Records
![Database](screenshots/04_database_view.png)

#### API Documentation
![FastAPI Docs](screenshots/05_fastapi_docs.png)


Conclusion

This project demonstrates a complete intelligent document processing pipeline integrating OCR, machine learning, NLP-based extraction, persistence and a user-friendly interface.





