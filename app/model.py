import os

from transformers import pipeline

MODEL_NAME = os.getenv(
    "MODEL_NAME", "distilbert-base-uncased-finetuned-sst-2-english"
)


def load_pipeline():
    return pipeline("sentiment-analysis", model=MODEL_NAME)


_classifier = None


def get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = load_pipeline()
    return _classifier


def predict(text: str):
    result = get_classifier()(text)[0]
    return {"label": result["label"], "score": float(result["score"])}
