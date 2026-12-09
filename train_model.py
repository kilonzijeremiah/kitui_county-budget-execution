
import numpy as np
import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

from config import (
    NUMERIC_FEATURES,
    CATEGORICAL_FEATURES,
    FEATURE_COLUMNS,
    TARGET
)

# Reproducibility
np.random.seed(42)

# Synthetic departments
departments = [
    "Health",
    "Education",
    "Agriculture",
    "Roads and Transport",
    "Water",
    "Finance",
    "Public Administration",
    "Lands and Housing",
    "Trade and Industry",
    "Environment"
]

records = []

# Generate synthetic historical records
for department in departments:

    department_factor = np.random.uniform(0.65, 0.95)

    for year in range(2013, 2026):

        previous_expenditure = np.random.uniform(
            10_000_000, 100_000_000
        )

        previous_execution = np.random.uniform(40, 90)

        for quarter in range(1, 5):

            quarterly_budget = np.random.uniform(
                15_000_000, 120_000_000
            )

            recurrent_budget = quarterly_budget * np.random.uniform(
                0.4, 0.7
            )

            development_budget = (
                quarterly_budget - recurrent_budget
            )

            planned_releases = quarterly_budget * np.random.uniform(
                0.65, 1.0
            )

            revenue_received = np.random.uniform(
                5_000_000, 50_000_000
            )

            previous_year_expenditure = np.random.uniform(
                10_000_000, 100_000_000
            )

            previous_year_execution = np.random.uniform(
                40, 90
            )

            execution = (
                0.30 * previous_execution
                + 0.25 * previous_year_execution
                + 0.20 * (planned_releases / quarterly_budget * 100)
                + 0.15 * department_factor * 100
                + 0.10 * np.random.uniform(50, 90)
                + np.random.normal(0, 4)
            )

            execution = np.clip(execution, 10, 100)

            records.append({
                "financial_year_start": year,
                "quarter_number": quarter,
                "quarterly_budget": quarterly_budget,
                "recurrent_budget": recurrent_budget,
                "development_budget": development_budget,
                "planned_exchequer_releases": planned_releases,
                "revenue_received": revenue_received,
                "previous_quarter_expenditure": previous_expenditure,
                "previous_quarter_execution_rate_pct": previous_execution,
                "same_quarter_previous_year_expenditure": previous_year_expenditure,
                "same_quarter_previous_year_execution_rate_pct": previous_year_execution,
                "department": department,
                TARGET: execution
            })

            previous_expenditure = (
                quarterly_budget * execution / 100
            )

            previous_execution = execution

# Create dataset
df = pd.DataFrame(records)

X = df[FEATURE_COLUMNS]
y = df[TARGET]

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        (
            "numeric",
            StandardScaler(),
            NUMERIC_FEATURES
        ),
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            CATEGORICAL_FEATURES
        )
    ]
)

# Model pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    (
        "regressor",
        RandomForestRegressor(
            n_estimators=200,
            random_state=42,
            max_depth=12,
            min_samples_leaf=2
        )
    )
])

# Training and evaluation
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Synthetic model training completed.")
print("MAE:", mean_absolute_error(y_test, predictions))
print("R2:", r2_score(y_test, predictions))

# Train final model using all synthetic records
model.fit(X, y)

# Save model
joblib.dump(
    model,
    "budget_execution_model.pkl"
)

# Save synthetic data for testing
df.to_csv(
    "synthetic_budget_data.csv",
    index=False
)

print("Model saved: budget_execution_model.pkl")
print("Dataset saved: synthetic_budget_data.csv")
