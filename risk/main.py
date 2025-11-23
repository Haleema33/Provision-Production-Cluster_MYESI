from fastapi import FastAPI

app = FastAPI(title="MYESI Risk Service", version="1.0.0")


@app.get("/risk")
def root():
    return {"service": "risk", "status": "running"}
