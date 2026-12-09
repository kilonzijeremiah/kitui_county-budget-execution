
import streamlit as st
import pandas as pd
import plotly.express as px

from src.calculations import calculate_department_performance

st.set_page_config(
    page_title="Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Budget Performance Dashboard")

st.write(
    "Analyse departmental budget execution and forecast performance."
)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload Budget Performance Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        required_columns = [
            "department",
            "quarterly_budget",
            "previous_quarter_expenditure",
            "predicted_execution_rate_pct"
        ]

        missing = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing columns: {missing}"
            )

        summary = calculate_department_performance(df)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Departments",
            df["department"].nunique()
        )

        col2.metric(
            "Total Budget",
            f"{df['quarterly_budget'].sum():,.2f}"
        )

        col3.metric(
            "Total Expenditure",
            f"{df['previous_quarter_expenditure'].sum():,.2f}"
        )

        col4.metric(
            "Average Forecast",
            f"{df['predicted_execution_rate_pct'].mean():.2f}%"
        )

        st.markdown("---")

        st.subheader("Departmental Performance")

        st.dataframe(
            summary,
            use_container_width=True
        )

        st.subheader("Predicted Execution by Department")

        fig = px.bar(
            df,
            x="department",
            y="predicted_execution_rate_pct",
            color="department",
            title="Departmental Predicted Execution Rates",
            labels={
                "department": "Department",
                "predicted_execution_rate_pct": "Predicted Execution (%)"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Budget Allocation by Department")

        budget_fig = px.pie(
            df,
            names="department",
            values="quarterly_budget",
            title="Departmental Budget Distribution"
        )

        st.plotly_chart(
            budget_fig,
            use_container_width=True
        )

    except Exception as e:
        st.error(f"Dashboard error: {e}")

else:
    st.info(
        "Upload a dataset containing actual expenditure "
        "and predicted execution rates to view the dashboard."
    )
