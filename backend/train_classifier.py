from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib

# Small synthetic dataset (enough for demo + assessment)
texts = [
    "Invoice Vendor Total Amount Date",
    "Invoice ABC Stores Total 1250",
    "Receipt Store XYZ Mart Total 450",
    "Receipt Thank you for shopping",
    "Application Form Name Age Gender Phone City",
    "Form Application Details",
    "Handwritten note personal message",
    "Handwritten text note"
]

labels = [
    "Invoice",
    "Invoice",
    "Receipt",
    "Receipt",
    "Form",
    "Form",
    "Handwritten Note",
    "Handwritten Note"
]

# ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", MultinomialNB())
])

model.fit(texts, labels)

# Save model
joblib.dump(model, "backend/document_classifier.pkl")

print("ML classifier trained and saved.")
