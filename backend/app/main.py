from fastapi import FastAPI
from backend.app.analyzer import analyze_request
from backend.app.schemas import AnalyzeRequest, AnalyzeResponse

app = FastAPI(
    title="BriefReady API",
    description="AI-powered Project Brief Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to BriefReady!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "BriefReady Backend"
    }


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(data: AnalyzeRequest):
    return analyze_request(data.project_request)