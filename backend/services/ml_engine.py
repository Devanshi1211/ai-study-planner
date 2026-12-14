from pathlib import Path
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
    """Loads the dataset once and serves Random Forest & KMeans predictions."""

    def __init__(self):
        self.df = None
        self.rf_model = None
        self.kmeans = None
        self.r2_accuracy = 0.0
        self._initialize()

    def _load_data(self):
        df = pd.read_csv(DATASET_PATH)
        df.columns = df.columns.str.strip().str.lower()
        if "name" in df.columns:
            df = df.drop(columns=["name"])
        return df.dropna()

    def _initialize(self):
        self.df = self._load_data()
        MODELS_DIR.mkdir(parents=True, exist_ok=True)

        if RF_MODEL_PATH.exists() and KM_MODEL_PATH.exists():
            self.rf_model = joblib.load(RF_MODEL_PATH)
            self.kmeans = joblib.load(KM_MODEL_PATH)
        else:
            X = self.df[FEATURE_COLUMNS]
            y = self.df["performance"]

            self.rf_model = RandomForestRegressor(n_estimators=50)
            self.rf_model.fit(X, y)

            self.kmeans = KMeans(n_clusters=3, random_state=42)
            self.kmeans.fit(self.df[["study_hours", "performance"]])

            joblib.dump(self.rf_model, RF_MODEL_PATH)
            joblib.dump(self.kmeans, KM_MODEL_PATH)

        y_pred = self.rf_model.predict(self.df[FEATURE_COLUMNS])
        self.r2_accuracy = float(r2_score(self.df["performance"], y_pred))

    def predict(self, inputs: dict) -> dict:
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
            "model_accuracy": round(self.r2_accuracy * 100, 2),
        }


ml_engine = StudyMLEngine()
