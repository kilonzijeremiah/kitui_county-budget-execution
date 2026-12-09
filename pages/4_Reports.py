
import streamlit as st
import pandas as pd

from src.reports import (
    generate_excel_report,
    generate_pdf_report
)

st.set_page_config(
    page_title="Budget Reports",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Quarterly Budget Reports")

st.write(
    "Generate and download departmental budget execution "
    "and forecasting reports for Kitui County."
)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload Budget Forecast Results",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        # Read uploaded file
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        # Required prediction result columns
        required_columns = [
            "department",
            "financial_year_start",
            "quarter_number",
            "predicted_execution_rate_pct"
        ]

        missing = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing:
            st.error(
                f"Missing required columns: {missing}"
            )

            st.info(
                "Please upload the file downloaded from "
                "the Predict Execution page after running "
                "your machine learning model."
            )

        elif df.empty:
            st.error("The uploaded dataset is empty.")

        else:
            # Validate forecast values
            df["predicted_execution_rate_pct"] = pd.to_numeric(
                df["predicted_execution_rate_pct"],
                errors="coerce"
            )

            df["financial_year_start"] = pd.to_numeric(
                df["financial_year_start"],
                errors="coerce"
            )

            df["quarter_number"] = pd.to_numeric(
                df["quarter_number"],
                errors="coerce"
            )

            if df[required_columns[1:]].isnull().any().any():
                st.error(
                    "Some financial year, quarter or forecast "
                    "values are missing or invalid."
                )
                st.stop()

            if not df["quarter_number"].between(1, 4).all():
                st.error("Quarter number must be between 1 and 4.")
                st.stop()

            if not df["predicted_execution_rate_pct"].between(
                0, 100
            ).all():
                st.error(
                    "Predicted execution rates must be between 0 and 100."
                )
                st.stop()

            st.success("Report data loaded successfully.")

            # Report summary
            st.subheader("Forecast Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Departments",
                df["department"].nunique()
            )

            col2.metric(
                "Forecast Records",
                len(df)
            )

            col3.metric(
                "Average Predicted Execution",
                f"{df['predicted_execution_rate_pct'].mean():.2f}%"
            )

            st.markdown("---")

            # Preview
            st.subheader("Report Preview")

            st.dataframe(
                df,
                width="stretch",
                hide_index=True
            )

            st.markdown("---")

            # Generate reports
            st.subheader("Generate Reports")

            col1, col2 = st.columns(2)

            with col1:
                excel_file = generate_excel_report(df)

                st.download_button(
                    label="📊 Download Excel Report",
                    data=excel_file,
                    file_name="kitui_quarterly_budget_report.xlsx",
                    mime=(
                        "application/vnd.openxmlformats-officedocument."
                        "spreadsheetml.sheet"
                    ),
                    width="stretch"
                )

            with col2:
                pdf_file = generate_pdf_report(df)

                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_file,
                    file_name="kitui_quarterly_budget_report.pdf",
                    mime="application/pdf",
                    width="stretch"
                )

    except Exception as e:
        st.error(f"Report generation failed: {e}")

else:
    st.info(
        "Upload forecast results generated from the "
        "Predict Execution page to create reports."
    )
