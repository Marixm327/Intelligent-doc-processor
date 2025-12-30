import joblib
import os

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "document_classifier.pkl"
)

# Load model once
ml_model = joblib.load(MODEL_PATH)

def classify_document_ml(text: str) -> str:
    prediction = ml_model.predict([text])
    return prediction[0]

#fallback wrapper
def classify_document(text: str) -> str:
    try:
        return classify_document_ml(text)
    except Exception:
        return "Handwritten Note"