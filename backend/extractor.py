from rapidfuzz import fuzz
import re

# Hindi digit normalization
HINDI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")

def normalize_text(text: str) -> str:
    text = text.translate(HINDI_DIGITS)
    text = text.replace("O", "0").replace("I", "1").replace("l", "1")
    return text


def extract_entities(text: str, doc_type: str) -> dict:
    text = normalize_text(text)
    tokens = text.split()

    if doc_type == "Receipt":
        return extract_receipt(tokens, text)

    if doc_type == "Invoice":
        return extract_invoice(tokens, text)

    if doc_type == "Form":
        return extract_form(tokens)

    return {}


# ---------------- RECEIPT ----------------
def extract_receipt(tokens, full_text):
    data = {"merchant": None, "date": None, "total_amount": None}

    STOP_WORDS = {"date", "total", "amount"}

    # -------- Merchant extraction --------
    for i, word in enumerate(tokens):
        if fuzz.partial_ratio(word.lower(), "store") > 70:
            merchant_tokens = []
            for t in tokens[i+1:]:
                if t.lower().strip(":") in STOP_WORDS:
                    break
                merchant_tokens.append(t)
            data["merchant"] = " ".join(merchant_tokens).strip()
            break

    # -------- Date extraction --------
    for token in tokens:
        if "/" in token and token.count("/") == 2:
            data["date"] = token
            break

    # -------- Total amount extraction --------
    numbers = re.findall(r"\d+(?:\.\d+)?", full_text)

    # Filter out year-like numbers (1900–2100)
    valid_amounts = [
        n for n in numbers
        if not (1900 <= float(n) <= 2100)
    ]

    if valid_amounts:
        data["total_amount"] = max(
            valid_amounts, key=lambda x: float(x)
        )

    return data




# ---------------- INVOICE ----------------
def extract_invoice(tokens, full_text):
    data = {"vendor": None, "date": None, "total_amount": None}

    for i, word in enumerate(tokens):
        if fuzz.partial_ratio(word.lower(), "vendor") > 80:
            data["vendor"] = " ".join(tokens[i+1:i+4])
            break

    for token in tokens:
        if re.match(r"\d{2}/\d{2}/\d{4}", token):
            data["date"] = token
            break

    numbers = re.findall(r"\d+(?:\.\d+)?", full_text)
    if numbers:
        data["total_amount"] = max(numbers, key=lambda x: float(x))

    return data


# ---------------- FORM ----------------
def extract_form(tokens):
    data = {
        "name": None,
        "age": None,
        "gender": None,
        "phone": None,
        "city": None
    }

    for i, word in enumerate(tokens):
        if fuzz.partial_ratio(word.lower(), "name") > 80:
            data["name"] = " ".join(tokens[i+1:i+3])

        if fuzz.partial_ratio(word.lower(), "age") > 80:
            if i + 1 < len(tokens) and tokens[i+1].isdigit():
                data["age"] = tokens[i+1]

        if fuzz.partial_ratio(word.lower(), "gender") > 80:
            data["gender"] = tokens[i+1] if i + 1 < len(tokens) else None

        if fuzz.partial_ratio(word.lower(), "phone") > 80:
            if i + 1 < len(tokens):
                data["phone"] = tokens[i+1]

        if fuzz.partial_ratio(word.lower(), "city") > 80:
            data["city"] = tokens[i+1] if i + 1 < len(tokens) else None

    return data
