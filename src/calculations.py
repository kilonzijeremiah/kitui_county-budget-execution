
import pandas as pd


def calculate_execution_rate(expenditure, budget):
    """Calculate budget execution rate."""

    if budget <= 0:
        return 0.0

    return (expenditure / budget) * 100


def calculate_budget_variance(budget, expenditure):
    """Calculate remaining budget allocation."""

    return budget - expenditure


def calculate_revenue_performance(actual_revenue, revenue_target):
    """Calculate revenue collection performance."""

    if revenue_target <= 0:
        return 0.0

    return (actual_revenue / revenue_target) * 100


def calculate_department_performance(df):
    """Summarise budget performance by department."""

    summary = (
        df.groupby("department", as_index=False)
        .agg(
            total_budget=("quarterly_budget", "sum"),
            total_expenditure=("previous_quarter_expenditure", "sum"),
            predicted_execution_rate=(
                "predicted_execution_rate_pct", "mean"
            )
        )
    )

    summary["budget_variance"] = (
        summary["total_budget"] - summary["total_expenditure"]
    )

    return summary
