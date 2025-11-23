from fastapi import FastAPI

app = FastAPI(title="MYESI Scanner Service", version="1.0.0")


@app.get("/scanner")
def root():
    return {"service": "scanner", "status": "running"}
