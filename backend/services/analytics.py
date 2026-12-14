from backend.services.ml_engine import ml_engine


def get_analytics_payload() -> dict:
    return dict(ml_engine.get_metadata())
