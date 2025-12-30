import sqlite3

def init_db():
    conn = sqlite3.connect("documents.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_type TEXT,
            confidence REAL,
            extracted_data TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_document(doc_type, confidence, extracted_data):
    conn = sqlite3.connect("documents.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO documents (doc_type, confidence, extracted_data)
        VALUES (?, ?, ?)
    """, (doc_type, confidence, str(extracted_data)))
    conn.commit()
    conn.close()
