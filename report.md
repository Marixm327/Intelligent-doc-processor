**Intelligent Document Processing System – Project Report**



**1. Introduction**

This project implements an Intelligent Document Processing (IDP) system designed to extract structured information from unstructured documents such as invoices, receipts, forms, and handwritten notes. The system supports both images and PDFs and handles printed as well as handwritten text in English and Hindi.



**2. Approach and Methodology**

The system follows a modular pipeline architecture:

**Document Input:** Users upload images or PDF documents through a web interface.



**OCR Processing:** Optical Character Recognition is performed using EasyOCR. Image preprocessing   techniques such as grayscale conversion and adaptive thresholding are applied to improve OCR accuracy.



**Document Classification (Machine Learning):** A lightweight machine learning model using Scikit-learn (Naive Bayes text classifier) is used to classify documents into categories such as Invoice, Receipt, Form, and Handwritten Note.



**Entity Extraction:** Based on the predicted document type, structured fields (e.g., vendor, date, total amount) are extracted using a rule-based and fuzzy NLP approach to handle OCR noise.



**Persistence and Export:** Extracted data is stored in a SQLite database and can be exported as a CSV file through the web interface.



**3. Challenges Faced and Solutions**

**OCR Noise and Handwriting Issues**

OCR output contained misread characters, especially for handwritten documents.

Solution: Image preprocessing and text normalization were applied, and low-confidence OCR results were flagged.



**Limitations of Regex-Based Extraction**

Regex alone was insufficient due to OCR errors.

Solution: Replaced pure regex with fuzzy rule-based NLP extraction.



**Database and Export Issues**

SQLite locking and CSV export issues were encountered.

Solution: Proper database connection handling and a backend CSV export endpoint were implemented.



**4. Accuracy and Evaluation**

Formal accuracy metrics were not calculated due to the limited dataset. However:

* Printed documents achieved high OCR confidence
* Handwritten documents showed lower confidence and were flagged
* The ML classifier performed adequately for document categorization



**5. Future Improvements**

* Train ML models on larger datasets
* Improve handwritten OCR accuracy
* Add support for additional document types
* Introduce a frontend dashboard for database records
* Implement confidence-based human review



**6. Conclusion**

The project successfully demonstrates an end-to-end intelligent document processing system combining OCR, machine learning, NLP-based extraction, database persistence, and export functionality.

