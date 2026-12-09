# Payment Webhook Gateway

Payment Webhook Gateway is a simple service that receives payment webhooks from various payment providers and forwards them to your specified endpoint. It supports multiple payment providers and allows you to easily manage and test webhook integrations.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Docs: http://localhost:8000/docs   Health: http://localhost:8000/health

## Tests

```bash
pytest
```
