from backend.services.ml_engine import ml_engine


def get_analytics_payload() -> dict:
    df = ml_engine.df
    sample_df = df.sample(n=min(240, len(df)), random_state=42)

    focus_vs_performance = [
        {
            "focus_level": float(row["focus_level"]),
            "performance": float(row["performance"]),
        }
        for _, row in sample_df.iterrows()
    ]

    cluster_series = ml_engine.kmeans.predict(df[["study_hours", "performance"]])
    cluster_counts = {0: 0, 1: 0, 2: 0}
    for cid in cluster_series:
        cluster_counts[int(cid)] = cluster_counts.get(int(cid), 0) + 1

    cluster_distribution = [
        {"group": "Group 1: Average Learner", "count": cluster_counts[0]},
        {"group": "Group 2: Top Performer", "count": cluster_counts[1]},
        {"group": "Group 3: Needs Improvement", "count": cluster_counts[2]},
    ]

    habit_averages = [
        {"metric": "Sleep (hrs)", "average": round(float(df["sleep_hours"].mean()), 2)},
        {"metric": "Focus (/10)", "average": round(float(df["focus_level"].mean()), 2)},
        {"metric": "Stress (/10)", "average": round(float(df["stress_level"].mean()), 2)},
        {"metric": "Screen (hrs)", "average": round(float(df["screen_time"].mean()), 2)},
        {"metric": "Activity (hrs)", "average": round(float(df["physical_activity"].mean()), 2)},
    ]

    return {
        "total_records": int(len(df)),
        "model_accuracy": round(ml_engine.r2_accuracy * 100, 2),
        "r2_score": round(ml_engine.r2_accuracy, 4),
        "dataset_averages": {
            "performance": round(float(df["performance"].mean()), 2),
            "sleep_hours": round(float(df["sleep_hours"].mean()), 2),
            "focus_level": round(float(df["focus_level"].mean()), 2),
            "attendance": round(float(df["attendance"].mean()), 2),
            "study_hours": round(float(df["study_hours"].mean()), 2),
        },
        "focus_vs_performance": focus_vs_performance,
        "cluster_distribution": cluster_distribution,
        "habit_averages": habit_averages,
    }
