
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone

app = FastAPI(
    title="SafeRoute AI API",
    description=(
        "Backend API for intelligent safety-aware "
        "navigation and road risk analysis."
    ),
    version="1.0.0-dev",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Allow requests from our local React frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


@app.get("/", tags=["General"])
def root():
    return {
        "message": "Welcome to SafeRoute AI API",
        "version": "1.0.0-dev",
        "team": "NaviSentinels",
        "status": "running"
    }


@app.get("/api/v1/health", tags=["System"])
def health_check():
    return {
        "status": "healthy",
        "service": "SafeRoute AI Backend",
        "version": "1.0.0-dev",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


@app.get("/api/v1/project", tags=["Project"])
def project_information():
    return {
        "name": "SafeRoute AI",
        "team": "NaviSentinels",
        "version": "1.0.0-dev",
        "domain": "Smart Mobility and Road Safety",
        "description": (
            "Safety-aware route comparison "
            "and road risk analysis."
        ),
        "development_stage": "Phase 1"
    }


@app.get("/api/v1/features", tags=["Project"])
def project_features():
    return {
        "implemented": [
            "React landing page",
            "REST API foundation",
            "Health check endpoint",
            "Automatic API documentation"
        ],
        "planned": [
            "Interactive map",
            "Alternative route generation",
            "Road risk analysis",
            "Safety scoring",
            "Explainable recommendations"
        ]
    }
