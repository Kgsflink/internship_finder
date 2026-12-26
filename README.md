# Project 5: MLOps Pipeline – Hugging Face Model to Production

Developed by Gopal.

## Overview
FastAPI service wrapping `distilbert-base-uncased-finetuned-sst-2-english` for sentiment analysis, containerized with Docker, CI/CD via GitHub Actions, deployable to Kubernetes, with Prometheus/Grafana monitoring.

## Model
https://huggingface.co/distilbert-base-uncased-finetuned-sst-2-english

## Resources
- https://github.com/sayakpaul/ml-deployment-k8s-fastapi
- https://github.com/Proteusiq/huggingfastapi
- https://fastapi.tiangolo.com/deployment/docker/

## Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Docker
```bash
docker build -t hf-sentiment .
docker run -p 8000:8000 hf-sentiment
```

## Test
```bash
pytest -q
curl -X POST http://localhost:8000/predict -H 'Content-Type: application/json' -d '{"text":"I love this"}'
```

## Kubernetes
```bash
kubectl apply -f k8s/
```

## Monitoring
Prometheus scrapes /metrics; Grafana at http://localhost:3000.
