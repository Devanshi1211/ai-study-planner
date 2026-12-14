from io import BytesIO
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from backend.database import db_client
from backend.schemas.study import AssessmentInput, AssistantQuery, TaskUpdateInput
from backend.services.analytics import get_analytics_payload
from backend.services.ml_engine import ml_engine
from backend.services.planner import generate_study_plan
from backend.services.recommendations import generate_recommendations, get_ai_response
from backend.services.reports import build_pdf_bytes

router = APIRouter(prefix="/api", tags=["study-planner"])


@router.get("/health")
def health_check():
    metadata = ml_engine.get_metadata()
    return {
        "status": "ok",
        "database_mode": db_client.mode,
        "dataset_records": metadata["total_records"],
        "model_accuracy": metadata["model_accuracy"],
    }


@router.get("/dashboard")
def get_dashboard():
    latest = db_client.get_latest_assessment()
    history = db_client.get_assessment_history(limit=5)
    analytics = get_analytics_payload()
    return {
        "has_assessment": latest is not None,
        "latest": latest,
        "recent_assessments": history,
        "dataset_averages": analytics["dataset_averages"],
        "model_accuracy": analytics["model_accuracy"],
    }


@router.post("/assessment")
def submit_assessment(payload: AssessmentInput):
    inputs = payload.model_dump()
    prediction = ml_engine.predict(inputs)
    study_plan = generate_study_plan(prediction["raw_score"])
    recommendations = generate_recommendations(inputs, prediction["raw_score"])

    saved_doc = db_client.save_assessment_bundle(
        inputs=inputs,
        prediction=prediction,
        study_plan=study_plan,
        recommendations=recommendations,
    )
    return saved_doc


@router.post("/predict")
def predict_only(payload: AssessmentInput):
    inputs = payload.model_dump()
    return ml_engine.predict(inputs)


@router.post("/study-plan")
def create_study_plan_only(payload: AssessmentInput):
    inputs = payload.model_dump()
    prediction = ml_engine.predict(inputs)
    return {
        "prediction": prediction,
        "study_plan": generate_study_plan(prediction["raw_score"]),
    }


@router.get("/analytics")
def analytics():
    latest = db_client.get_latest_assessment()
    payload = get_analytics_payload()
    payload["latest_assessment"] = latest
    return payload


@router.post("/recommendations")
def recommendations_only(payload: AssessmentInput):
    inputs = payload.model_dump()
    prediction = ml_engine.predict(inputs)
    return {
        "predicted_score": prediction["predicted_score"],
        "recommendations": generate_recommendations(inputs, prediction["raw_score"]),
    }


@router.get("/assessments/history")
def assessment_history(limit: int = 20):
    return {"items": db_client.get_assessment_history(limit=limit)}


@router.patch("/study-plan/tasks/{task_id}")
def toggle_study_task(task_id: str, payload: TaskUpdateInput):
    updated_plan = db_client.update_task_completion(task_id, payload.completed)
    if updated_plan is None:
        raise HTTPException(status_code=404, detail="Study task not found")
    return updated_plan


@router.get("/reports/{assessment_id}/pdf")
def download_pdf_report(assessment_id: str):
    doc = db_client.get_assessment_by_id(assessment_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="Assessment not found")
    try:
        pdf_bytes = build_pdf_bytes(doc)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    return StreamingResponse(
        BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="study_report_{assessment_id[:8]}.pdf"'},
    )


@router.post("/assistant")
def quick_assistant(payload: AssistantQuery):
    return {"reply": get_ai_response(payload.text)}
