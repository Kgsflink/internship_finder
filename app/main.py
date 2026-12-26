from fastapi import FastAPI
from prometheus_client import Counter, Histogram, make_asgi_app

from app.model import predict
from app.schemas import PredictRequest, PredictResponse

app = FastAPI(title="HF Sentiment MLOps API", version="1.0.0")

REQUESTS = Counter("predict_requests_total", "Total predict requests")
LATENCY = Histogram("predict_latency_seconds", "Predict latency")

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
def predict_endpoint(req: PredictRequest):
    REQUESTS.inc()
    with LATENCY.time():
        result = predict(req.text)
    return result
