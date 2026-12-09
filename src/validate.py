
import pandas as pd

from config import FEATURE_COLUMNS, REQUIRED_COLUMNS


def validate_columns(df: pd.DataFrame):
    """Validate historical budget data columns."""

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df.empty:
        raise ValueError("The uploaded dataset is empty.")

    return True


def validate_prediction_data(df: pd.DataFrame):
    """Validate input data before model prediction."""

    missing_columns = [
        column for column in FEATURE_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required features: {missing_columns}"
        )

    if df.empty:
        raise ValueError("The uploaded dataset is empty.")

    missing_values = df[FEATURE_COLUMNS].isnull().sum()
    missing_features = missing_values[missing_values > 0]

    if not missing_features.empty:
        raise ValueError(
            "Missing values found:\n"
            + missing_features.to_string()
        )

    if not df["quarter_number"].between(1, 4).all():
        raise ValueError(
            "Quarter number must be between 1 and 4."
        )

    return True


def validate_training_data(df: pd.DataFrame):
    """Validate data used to train the machine learning model."""

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df.empty:
        raise ValueError("The training dataset is empty.")

    missing_values = df[REQUIRED_COLUMNS].isnull().sum()
    missing_features = missing_values[missing_values > 0]

    if not missing_features.empty:
        raise ValueError(
            "Missing values found:\n"
            + missing_features.to_string()
        )

    if not df["quarter_number"].between(1, 4).all():
        raise ValueError("Quarter number must be between 1 and 4.")

    if not df["target_execution_rate_pct"].between(0, 100).all():
        raise ValueError(
            "Execution rate must be between 0 and 100."
        )

    return True
