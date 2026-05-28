from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from detectors.log_detector import LogDetector
from pydantic import BaseModel

log_detector = LogDetector()

app = FastAPI(
    title="ThreatHunter Pro API",
    description="Multi-domain threat hunting engine",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "online", "tool": "ThreatHunter Pro"}

@app.get("/api/health")
def health():
    return {"status": "healthy"}

class LogAnalysisRequest(BaseModel):
    log_entries: list[str]
    log_type: str = "syslog"

@app.post("/api/analyze/logs")
def analyze_logs(request: LogAnalysisRequest):
    findings = log_detector.analyze(request.log_entries, request.log_type)
    return {
        "domain": "logs",
        "findings": findings,
        "total_events": len(request.log_entries)
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)