from fastapi import FastAPI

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