
import joblib
import pandas as pd

from config import MODEL_PATH, FEATURE_COLUMNS
from src.validate import validate_prediction_data


def load_model():
    """Load the trained budget execution model."""

    try:
        return joblib.load(MODEL_PATH)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Trained model not found at {MODEL_PATH}. "
            "Upload your trained model into the models folder."
        )


def predict_execution(df: pd.DataFrame):
    """Predict budget execution rates."""

    validate_prediction_data(df)

    model = load_model()

    # Select features in the exact training order
    X = df[FEATURE_COLUMNS].copy()

    predictions = model.predict(X)

    results = df.copy()

    results["predicted_execution_rate_pct"] = predictions

    # Keep predictions within the valid percentage range
    results["predicted_execution_rate_pct"] = (
        results["predicted_execution_rate_pct"]
        .clip(0, 100)
    )

    return results
