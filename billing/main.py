from fastapi import FastAPI

app = FastAPI(title="MYESI Billing Service", version="1.0.0")


@app.get("/billing")
def root():
    return {"service": "billing", "status": "running"}

@app.get("billing/health")
def health():
    return {"service": "billing", "status": "ok"}