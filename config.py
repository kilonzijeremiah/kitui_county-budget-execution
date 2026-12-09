
# ==========================================
# KITUI COUNTY BUDGET EXECUTION FORECASTING
# SYSTEM CONFIGURATION
# ==========================================

APP_NAME = "Kitui County Budget Execution Forecasting System"

APP_VERSION = "1.0.0"

COUNTY_NAME = "Kitui County"

MODEL_PATH = "models/budget_execution_model.pkl"

TARGET = "target_execution_rate_pct"

NUMERIC_FEATURES = [
    "financial_year_start",
    "quarter_number",
    "quarterly_budget",
    "recurrent_budget",
    "development_budget",
    "planned_exchequer_releases",
    "revenue_received",
    "previous_quarter_expenditure",
    "previous_quarter_execution_rate_pct",
    "same_quarter_previous_year_expenditure",
    "same_quarter_previous_year_execution_rate_pct",
]

CATEGORICAL_FEATURES = [
    "department",
]

FEATURE_COLUMNS = NUMERIC_FEATURES + CATEGORICAL_FEATURES

REQUIRED_COLUMNS = FEATURE_COLUMNS + [TARGET]

QUARTERS = ["Q1", "Q2", "Q3", "Q4"]
