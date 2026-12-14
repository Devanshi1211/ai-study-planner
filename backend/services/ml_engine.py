import gc
import json
import os
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import joblib
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

BACKEND_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = BACKEND_DIR.parent
DATASET_PATH = PROJECT_ROOT / "data (1).csv"
MODELS_DIR = BACKEND_DIR / "ml_models"
RF_MODEL_PATH = MODELS_DIR / "random_forest.joblib"
KM_MODEL_PATH = MODELS_DIR / "kmeans.joblib"
METADATA_PATH = MODELS_DIR / "metadata.json"

FEATURE_COLUMNS = [
    "sleep_hours",
    "focus_level",
    "stress_level",
    "screen_time",
    "physical_activity",
    "attendance",
    "previous_marks",
]


class StudyMLEngine:
    """Lazy-loads Random Forest & KMeans models and precomputed analytics metadata."""

    def __init__(self):
        self.rf_model = None
        self.kmeans = None
        self._metadata = None

    def _load_data(self):
        use_cols = ["study_hours", *FEATURE_COLUMNS, "performance"]
        df = pd.read_csv(
            DATASET_PATH,
            usecols=lambda col: col.strip().lower() in use_cols,
        )
        df.columns = df.columns.str.strip().str.lower()
        return df.dropna()

    def _compute_and_save_metadata(self, df, rf_model, kmeans):
        y_pred = rf_model.predict(df[FEATURE_COLUMNS])
        r2 = float(r2_score(df["performance"], y_pred))
        del y_pred

        sample_df = df.sample(n=min(240, len(df)), random_state=42)
        focus_vs_performance = [
            {
                "focus_level": float(row["focus_level"]),
                "performance": float(row["performance"]),
            }
            for _, row in sample_df.iterrows()
        ]
        del sample_df

        cluster_series = kmeans.predict(df[["study_hours", "performance"]])
        cluster_counts = {0: 0, 1: 0, 2: 0}
        for cid in cluster_series:
            cluster_counts[int(cid)] = cluster_counts.get(int(cid), 0) + 1
        del cluster_series

        metadata = {
            "total_records": int(len(df)),
            "model_accuracy": round(r2 * 100, 2),
            "r2_score": round(r2, 4),
            "dataset_averages": {
                "performance": round(float(df["performance"].mean()), 2),
                "sleep_hours": round(float(df["sleep_hours"].mean()), 2),
                "focus_level": round(float(df["focus_level"].mean()), 2),
                "attendance": round(float(df["attendance"].mean()), 2),
                "study_hours": round(float(df["study_hours"].mean()), 2),
            },
            "focus_vs_performance": focus_vs_performance,
            "cluster_distribution": [
                {"group": "Group 1: Average Learner", "count": cluster_counts[0]},
                {"group": "Group 2: Top Performer", "count": cluster_counts[1]},
                {"group": "Group 3: Needs Improvement", "count": cluster_counts[2]},
            ],
            "habit_averages": [
                {"metric": "Sleep (hrs)", "average": round(float(df["sleep_hours"].mean()), 2)},
                {"metric": "Focus (/10)", "average": round(float(df["focus_level"].mean()), 2)},
                {"metric": "Stress (/10)", "average": round(float(df["stress_level"].mean()), 2)},
                {"metric": "Screen (hrs)", "average": round(float(df["screen_time"].mean()), 2)},
                {"metric": "Activity (hrs)", "average": round(float(df["physical_activity"].mean()), 2)},
            ],
        }
        MODELS_DIR.mkdir(parents=True, exist_ok=True)
        METADATA_PATH.write_text(json.dumps(metadata), encoding="utf-8")
        return metadata

    def _ensure_models_loaded(self):
        if self.rf_model is not None and self.kmeans is not None:
            return

        MODELS_DIR.mkdir(parents=True, exist_ok=True)
        if RF_MODEL_PATH.exists() and KM_MODEL_PATH.exists():
            self.rf_model = joblib.load(RF_MODEL_PATH)
            self.kmeans = joblib.load(KM_MODEL_PATH)
            if not METADATA_PATH.exists():
                df = self._load_data()
                self._metadata = self._compute_and_save_metadata(df, self.rf_model, self.kmeans)
                del df
                gc.collect()
            return

        df = self._load_data()
        X = df[FEATURE_COLUMNS]
        y = df["performance"]

        rf_model = RandomForestRegressor(
            n_estimators=50,
            max_depth=14,
            min_samples_leaf=5,
            random_state=42,
            n_jobs=1,
        )
        rf_model.fit(X, y)

        kmeans = KMeans(n_clusters=3, random_state=42)
        kmeans.fit(df[["study_hours", "performance"]])

        joblib.dump(rf_model, RF_MODEL_PATH, compress=3)
        joblib.dump(kmeans, KM_MODEL_PATH, compress=3)
        self._metadata = self._compute_and_save_metadata(df, rf_model, kmeans)

        del X, y, df
        gc.collect()

        self.rf_model = rf_model
        self.kmeans = kmeans

    def get_metadata(self) -> dict:
        if self._metadata is not None:
            return self._metadata
        if METADATA_PATH.exists():
            self._metadata = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
            return self._metadata
        self._ensure_models_loaded()
        return self._metadata

    def predict(self, inputs: dict) -> dict:
        self._ensure_models_loaded()
        metadata = self.get_metadata()

        user_data = [[
            inputs["sleep_hours"],
            inputs["focus_level"],
            inputs["stress_level"],
            inputs["screen_time"],
            inputs["physical_activity"],
            inputs["attendance"],
            inputs["previous_marks"],
        ]]
        predicted_score = float(self.rf_model.predict(user_data)[0])

        if predicted_score > 85:
            category = "Top Performer"
            advice = "Maintain consistency and practice mock tests"
        elif predicted_score > 60:
            category = "Average Student"
            advice = "Focus on revision and practice"
        else:
            category = "Needs Improvement"
            advice = "Increase study hours and reduce distractions"

        cluster_id = int(self.kmeans.predict([[inputs["sleep_hours"], predicted_score]])[0])
        if cluster_id == 0:
            cluster_label = "Group 1: Average Learner"
        elif cluster_id == 1:
            cluster_label = "Group 2: Top Performer"
        else:
            cluster_label = "Group 3: Needs Improvement"

        return {
            "predicted_score": round(predicted_score, 2),
            "raw_score": predicted_score,
            "category": category,
            "advice": advice,
            "cluster_id": cluster_id,
            "cluster_label": cluster_label,
            "model_accuracy": metadata["model_accuracy"],
        }


ml_engine = StudyMLEngine()
