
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
    "and forecasting reports."
)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload Budget Forecast Results",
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
            "financial_year_start",
            "quarter_number",
            "predicted_execution_rate_pct"
        ]

        missing = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required columns: {missing}"
            )

        st.success("Report data loaded successfully.")

        st.subheader("Report Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("Generate Reports")

        col1, col2 = st.columns(2)

        with col1:

            excel_file = generate_excel_report(df)

            st.download_button(
                label="📊 Download Excel Report",
                data=excel_file,
                file_name="kitui_quarterly_budget_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

        with col2:

            pdf_file = generate_pdf_report(df)

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_file,
                file_name="kitui_quarterly_budget_report.pdf",
                mime="application/pdf"
            )

    except Exception as e:
        st.error(f"Report generation failed: {e}")

else:
    st.info("Upload forecast results to generate reports.")
