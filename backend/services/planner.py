import uuid


def generate_study_plan(predicted_score: float) -> dict:
    """Preserves the exact existing timetable thresholds (< 60, < 85, >= 85)."""
    if predicted_score < 60:
        plan_name = "2-3 Hours Plan"
        total_duration = "2-3 hrs/day"
        daily_hours_numeric = 2.5
        tasks = [
            {
                "task_id": str(uuid.uuid4()),
                "title": "Basics Study",
                "time_slot": "04:00 PM - 05:00 PM",
                "duration": "60 mins",
                "activity_type": "study",
                "description": "Review foundational concepts and class notes step by step.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Short Break",
                "time_slot": "05:00 PM - 05:15 PM",
                "duration": "15 mins",
                "activity_type": "break",
                "description": "Hydrate, stretch, and rest your eyes away from screens.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Practice",
                "time_slot": "05:15 PM - 06:05 PM",
                "duration": "50 mins",
                "activity_type": "practice",
                "description": "Solve guided examples and foundational exercises.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Revision",
                "time_slot": "06:15 PM - 07:00 PM",
                "duration": "45 mins",
                "activity_type": "revision",
                "description": "Recap key formulas and summary points from today.",
                "completed": False,
            },
        ]
    elif predicted_score < 85:
        plan_name = "4-5 Hours Plan"
        total_duration = "4-5 hrs/day"
        daily_hours_numeric = 4.5
        tasks = [
            {
                "task_id": str(uuid.uuid4()),
                "title": "Core Subjects",
                "time_slot": "03:30 PM - 05:15 PM",
                "duration": "105 mins",
                "activity_type": "study",
                "description": "Focus on core subjects and priority chapters.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Refresh Break",
                "time_slot": "05:15 PM - 05:35 PM",
                "duration": "20 mins",
                "activity_type": "break",
                "description": "Take a short walk or healthy snack break.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Practice",
                "time_slot": "05:35 PM - 07:05 PM",
                "duration": "90 mins",
                "activity_type": "practice",
                "description": "Work through sample questions and timed problem sets.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Revision",
                "time_slot": "07:30 PM - 08:45 PM",
                "duration": "75 mins",
                "activity_type": "revision",
                "description": "Consolidate today's lessons using active recall.",
                "completed": False,
            },
        ]
    else:
        plan_name = "6+ Hours Plan"
        total_duration = "6+ hrs/day"
        daily_hours_numeric = 6.0
        tasks = [
            {
                "task_id": str(uuid.uuid4()),
                "title": "Deep Study",
                "time_slot": "02:30 PM - 04:45 PM",
                "duration": "135 mins",
                "activity_type": "study",
                "description": "Tackle advanced concepts with uninterrupted deep focus.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Recharge Break",
                "time_slot": "04:45 PM - 05:10 PM",
                "duration": "25 mins",
                "activity_type": "break",
                "description": "Step away from your desk to recharge energy.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Practice",
                "time_slot": "05:10 PM - 07:10 PM",
                "duration": "120 mins",
                "activity_type": "practice",
                "description": "Attempt full-length mock tests and previous exam papers.",
                "completed": False,
            },
            {
                "task_id": str(uuid.uuid4()),
                "title": "Revision",
                "time_slot": "07:45 PM - 09:30 PM",
                "duration": "105 mins",
                "activity_type": "revision",
                "description": "Refine weak areas and review high-yield summary notes.",
                "completed": False,
            },
        ]

    return {
        "plan_name": plan_name,
        "total_duration": total_duration,
        "daily_hours_numeric": daily_hours_numeric,
        "tasks": tasks,
    }
