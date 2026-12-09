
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
        # Load uploaded dataset
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        # Required columns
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
            st.error(f"Missing columns: {missing}")

            st.info(
                "Upload the prediction results generated "
                "from the Predict Execution page. "
                "The file must contain predicted_execution_rate_pct."
            )

        elif df.empty:
            st.error("The uploaded dataset is empty.")

        else:
            # Validate numerical data
            numeric_columns = [
                "quarterly_budget",
                "previous_quarter_expenditure",
                "predicted_execution_rate_pct"
            ]

            for col in numeric_columns:
                df[col] = pd.to_numeric(
                    df[col],
                    errors="coerce"
                )

            if df[numeric_columns].isnull().any().any():
                st.error(
                    "Some numerical columns contain missing "
                    "or invalid values. Please correct the dataset."
                )
                st.stop()

            if (df["quarterly_budget"] < 0).any():
                st.error("Quarterly budget cannot be negative.")
                st.stop()

            if (df["previous_quarter_expenditure"] < 0).any():
                st.error("Expenditure cannot be negative.")
                st.stop()

            if not df["predicted_execution_rate_pct"].between(
                0, 100
            ).all():
                st.error(
                    "Predicted execution rates must be between 0 and 100."
                )
                st.stop()

            if df["department"].isnull().any():
                st.error("Department names cannot be empty.")
                st.stop()

            # Calculate departmental summary
            summary = calculate_department_performance(df)

            # Key performance indicators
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
                "Previous Quarter Expenditure",
                f"{df['previous_quarter_expenditure'].sum():,.2f}"
            )

            col4.metric(
                "Average Forecast",
                f"{df['predicted_execution_rate_pct'].mean():.2f}%"
            )

            st.markdown("---")

            # Departmental performance table
            st.subheader("Departmental Performance")

            st.dataframe(
                summary,
                width="stretch",
                hide_index=True
            )

            # Predicted execution chart
            st.subheader("Predicted Execution by Department")

            fig = px.bar(
                summary,
                x="department",
                y="predicted_execution_rate",
                color="department",
                title="Departmental Predicted Execution Rates",
                labels={
                    "department": "Department",
                    "predicted_execution_rate": "Predicted Execution (%)"
                },
                text_auto=".2f"
            )

            fig.update_layout(
                yaxis_title="Predicted Execution (%)",
                xaxis_title="Department",
                yaxis_range=[0, 100],
                showlegend=False
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

            # Budget allocation chart
            st.subheader("Budget Allocation by Department")

            budget_summary = (
                df.groupby("department", as_index=False)
                ["quarterly_budget"]
                .sum()
            )

            budget_fig = px.pie(
                budget_summary,
                names="department",
                values="quarterly_budget",
                title="Departmental Budget Distribution"
            )

            st.plotly_chart(
                budget_fig,
                width="stretch"
            )

            # Download summary
            st.subheader("Download Performance Summary")

            csv_data = summary.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Departmental Summary (CSV)",
                data=csv_data,
                file_name="kitui_budget_performance_summary.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"Dashboard error: {e}")

else:
    st.info(
        "Upload a prediction results dataset containing "
        "department, quarterly budget, previous quarter "
        "expenditure and predicted execution rate."
    )
