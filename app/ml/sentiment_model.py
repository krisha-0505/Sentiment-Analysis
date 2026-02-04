from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import os


# Path to trained model directory
MODEL_DIR = os.path.join(
    os.path.dirname(__file__),
    "sentiment_model"
)

# Load tokenizer and model ONCE (important)
tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)

# Put model in eval mode
model.eval()


def predict_sentiment(text: str) -> dict:
    """
    Predict sentiment for a single review text
    """
    if not text or not text.strip():
        return {
            "text":text,
            "label": "unknown",
            "confidence": 0.0
        }

    inputs = tokenizer(
        text,
        truncation=True,
        padding=True,
        max_length=256,
        return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        probs = torch.softmax(logits, dim=1)

        confidence, predicted_class = torch.max(probs, dim=1)

    label_map = {
        0: "neutral",
        1: "positive",
        2: "negative"
    }

    return {
        "text": text,
        "label": label_map.get(predicted_class.item(), "unknown"),
        "confidence": round(confidence.item(), 4)
    }
