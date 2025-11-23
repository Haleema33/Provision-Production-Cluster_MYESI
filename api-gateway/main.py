from fastapi import FastAPI, Request
import requests

app = FastAPI(title="MYESI API Gateway", version="1.0.0")


@app.get("/")
def root():
    return {"service": "api-gateway", "status": "running"}

@app.get("/auth")
def get_auth():
    return requests.get("http://auth:80").json()

@app.get("/billing")
def get_billing():
    return requests.get("http://billing:80").json()

@app.get("/sbom")
def get_sbom():
    return requests.get("http://sbom:80").json()

@app.get("/scanner")
def get_scanner():
    return requests.get("http://scanner:80").json()

@app.get("/risk")
def get_risk():
    return requests.get("http://risk:80").json()