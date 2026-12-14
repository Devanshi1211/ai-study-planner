from datetime import datetime, timezone
import json
import os
from pathlib import Path
import uuid

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent / ".env")
except ImportError:
    pass

try:
    from pymongo import MongoClient, DESCENDING
    PYMONGO_AVAILABLE = True
except ImportError:
    MongoClient = None
    DESCENDING = -1
    PYMONGO_AVAILABLE = False

LOCAL_STORE_PATH = Path(__file__).resolve().parent / "local_store.json"


class StudyDatabase:
    """MongoDB persistence with automatic local JSON fallback when MongoDB is unavailable."""

    def __init__(self):
        self.mongo_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
        self.db_name = os.getenv("MONGODB_DB", "ai_study_planner")
        self.client = None
        self.db = None
        self.mode = "local_fallback"
        self._connect()

    def _connect(self):
        if not PYMONGO_AVAILABLE:
            self.mode = "local_fallback"
            return
        try:
            client = MongoClient(self.mongo_uri, serverSelectionTimeoutMS=1500)
            client.admin.command("ping")
            self.client = client
            self.db = client[self.db_name]
            self.mode = "mongodb"
        except Exception:
            self.client = None
            self.db = None
            self.mode = "local_fallback"

    def _read_local(self):
        if not LOCAL_STORE_PATH.exists():
            return {
                "assessments": [],
                "predictions": [],
                "study_plans": [],
                "recommendations": [],
                "reports": [],
            }
        try:
            return json.loads(LOCAL_STORE_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {
                "assessments": [],
                "predictions": [],
                "study_plans": [],
                "recommendations": [],
                "reports": [],
            }

    def _write_local(self, data):
        LOCAL_STORE_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def save_assessment_bundle(self, inputs, prediction, study_plan, recommendations):
        assessment_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()

        assessment_doc = {
            "assessment_id": assessment_id,
            "created_at": created_at,
            "inputs": inputs,
            "prediction": prediction,
            "study_plan": study_plan,
            "recommendations": recommendations,
        }

        if self.mode == "mongodb" and self.db is not None:
            self.db["assessments"].insert_one({**assessment_doc})
            self.db["predictions"].insert_one({
                "assessment_id": assessment_id,
                "created_at": created_at,
                **prediction,
            })
            self.db["study_plans"].insert_one({
                "assessment_id": assessment_id,
                "created_at": created_at,
                **study_plan,
            })
            self.db["recommendations"].insert_one({
                "assessment_id": assessment_id,
                "created_at": created_at,
                "items": recommendations,
            })
            self.db["reports"].insert_one({
                "assessment_id": assessment_id,
                "created_at": created_at,
                "predicted_score": prediction["predicted_score"],
                "category": prediction["category"],
            })
        else:
            store = self._read_local()
            store["assessments"].insert(0, assessment_doc)
            store["predictions"].insert(0, {"assessment_id": assessment_id, "created_at": created_at, **prediction})
            store["study_plans"].insert(0, {"assessment_id": assessment_id, "created_at": created_at, **study_plan})
            store["recommendations"].insert(0, {"assessment_id": assessment_id, "created_at": created_at, "items": recommendations})
            store["reports"].insert(0, {
                "assessment_id": assessment_id,
                "created_at": created_at,
                "predicted_score": prediction["predicted_score"],
                "category": prediction["category"],
            })
            self._write_local(store)

        return assessment_doc

    def get_latest_assessment(self):
        if self.mode == "mongodb" and self.db is not None:
            doc = self.db["assessments"].find_one({}, {"_id": 0}, sort=[("created_at", DESCENDING)])
            return doc
        store = self._read_local()
        return store["assessments"][0] if store["assessments"] else None

    def get_assessment_by_id(self, assessment_id):
        if self.mode == "mongodb" and self.db is not None:
            return self.db["assessments"].find_one({"assessment_id": assessment_id}, {"_id": 0})
        store = self._read_local()
        for item in store["assessments"]:
            if item["assessment_id"] == assessment_id:
                return item
        return None

    def get_assessment_history(self, limit=20):
        if self.mode == "mongodb" and self.db is not None:
            cursor = self.db["assessments"].find({}, {"_id": 0}).sort("created_at", DESCENDING).limit(limit)
            return list(cursor)
        store = self._read_local()
        return store["assessments"][:limit]

    def update_task_completion(self, task_id, completed):
        if self.mode == "mongodb" and self.db is not None:
            doc = self.db["assessments"].find_one({"study_plan.tasks.task_id": task_id}, {"_id": 0})
            if not doc:
                return None
            for task in doc["study_plan"]["tasks"]:
                if task["task_id"] == task_id:
                    task["completed"] = completed
            self.db["assessments"].update_one(
                {"assessment_id": doc["assessment_id"]},
                {"$set": {"study_plan.tasks": doc["study_plan"]["tasks"]}},
            )
            self.db["study_plans"].update_one(
                {"assessment_id": doc["assessment_id"]},
                {"$set": {"tasks": doc["study_plan"]["tasks"]}},
            )
            return doc["study_plan"]

        store = self._read_local()
        for doc in store["assessments"]:
            for task in doc["study_plan"]["tasks"]:
                if task["task_id"] == task_id:
                    task["completed"] = completed
                    self._write_local(store)
                    return doc["study_plan"]
        return None


db_client = StudyDatabase()
