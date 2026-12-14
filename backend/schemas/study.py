from pydantic import BaseModel, Field


class AssessmentInput(BaseModel):
    sleep_hours: float = Field(..., ge=4, le=10, description="Sleep hours per night (4-10)")
    focus_level: int = Field(..., ge=1, le=10, description="Focus level (1-10)")
    stress_level: int = Field(..., ge=1, le=10, description="Stress level (1-10)")
    screen_time: float = Field(..., ge=0, le=10, description="Daily non-study screen time (0-10)")
    physical_activity: float = Field(..., ge=0, le=5, description="Daily physical activity hours (0-5)")
    attendance: int = Field(..., ge=50, le=100, description="Attendance percentage (50-100)")
    previous_marks: int = Field(..., ge=0, le=100, description="Previous marks (0-100)")


class TaskUpdateInput(BaseModel):
    completed: bool


class AssistantQuery(BaseModel):
    text: str = Field(..., min_length=1, max_length=500)
