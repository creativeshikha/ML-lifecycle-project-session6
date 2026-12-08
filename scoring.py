from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().with_name("loan_model.joblib")
model = joblib.load(MODEL_PATH)
FEATURE_COLUMNS = list(model.feature_names_in_)
DEFAULT_CLASS_INDEX = list(model.classes_).index(1)


def score_application(data):
    features = pd.DataFrame([data], columns=FEATURE_COLUMNS)
    probability = float(model.predict_proba(features)[0, DEFAULT_CLASS_INDEX])

    if probability < 0.30:
        decision = "Approve"
    elif probability < 0.60:
        decision = "Review"
    else:
        decision = "Reject"

    return {"default_probability": round(probability, 3), "decision": decision}
