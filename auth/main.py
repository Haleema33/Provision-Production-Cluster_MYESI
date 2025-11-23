from fastapi import FastAPI

app = FastAPI(title="MYESI Auth Service", version="1.0.0")


@app.get("/auth")
def root():
    return {"service": "auth", "status": "running"}
