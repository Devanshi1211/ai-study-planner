def generate_recommendations(inputs: dict, predicted_score: float) -> list[dict]:
    """Preserves the exact existing recommendation conditions."""
    recommendations = []

    if inputs["focus_level"] < 5:
        recommendations.append({
            "id": "focus",
            "category": "Focus",
            "title": "Improve Focus",
            "message": "Improve focus using Pomodoro Technique",
            "description": "Studying in 25-minute focused intervals with 5-minute breaks reduces mental fatigue and improves recall.",
            "accent": "lavender",
        })

    if inputs["stress_level"] > 7:
        recommendations.append({
            "id": "stress",
            "category": "Stress Management",
            "title": "Manage Stress",
            "message": "Reduce stress with meditation",
            "description": "High stress lowers concentration; short breathing exercises and scheduled breaks keep your mind calm.",
            "accent": "peach",
        })

    if inputs["screen_time"] > 6:
        recommendations.append({
            "id": "screen",
            "category": "Screen Time",
            "title": "Reduce Screen Time",
            "message": "Reduce screen time",
            "description": "Limiting non-study screen exposure protects your attention span and supports deeper sleep.",
            "accent": "pink",
        })

    if inputs["physical_activity"] < 1:
        recommendations.append({
            "id": "physical",
            "category": "Physical Activity",
            "title": "Increase Physical Activity",
            "message": "Increase physical activity",
            "description": "Daily movement boosts energy, mood, and memory consolidation between study sessions.",
            "accent": "blue",
        })

    if predicted_score > 85:
        recommendations.append({
            "id": "performance",
            "category": "Academic Performance",
            "title": "Strong Performance",
            "message": "You're performing excellently!",
            "description": "Your current routine aligns with top-performing habits. Stay consistent with mock tests.",
            "accent": "mint",
        })

    return recommendations


def get_ai_response(text: str) -> str:
    """Preserved quick study assistant logic."""
    text = text.lower()
    if "focus" in text:
        return "Try Pomodoro technique (25 min study + 5 min break)"
    elif "stress" in text:
        return "Take breaks, meditate, and stay calm"
    elif "time" in text:
        return "Make a daily timetable and follow it consistently"
    elif "marks" in text:
        return "Practice previous papers and revise regularly"
    else:
        return "Stay consistent, revise daily, and avoid distractions"
