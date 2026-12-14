import logging
import os
from pathlib import Path
import sys

# Ensure project root is importable whether launched from backend/ or project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.routes.api import router as api_router

logger = logging.getLogger("ai_study_planner")

app = FastAPI(
    title="AI Smart Study Planner API",
    version="1.0.0",
    description="FastAPI backend for Random Forest prediction, KMeans grouping, timetable planning, and PDF reports.",
)

DEFAULT_CORS_ORIGINS = ",".join([
    "https://ai-study-planner-devanshi.onrender.com",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:4173",
])

cors_origins_env = os.getenv("CORS_ORIGINS", DEFAULT_CORS_ORIGINS)
allowed_origins = [
    origin.strip().rstrip("/")
    for origin in cors_origins_env.split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred while processing your request."},
    )


app.include_router(api_router)
