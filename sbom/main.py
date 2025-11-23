from fastapi import FastAPI

app = FastAPI(title="MYESI SBOM Service", version="1.0.0")


@app.get("/sbom")
def root():
    return {"service": "sbom", "status": "running"}
