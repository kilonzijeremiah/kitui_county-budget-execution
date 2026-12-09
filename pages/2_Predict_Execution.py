
import streamlit as st
import pandas as pd

from src.predict import predict_execution
from src.validate import validate_prediction_data
from src.reports import generate_excel_report, generate_pdf_report

st.set_page_config(
    page_title="Budget Execution Prediction",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Quarterly Budget Execution Prediction")

st.write(
    "Upload departmental financial data to predict "
    "the next quarter's budget execution rates."
)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload Forecast Input Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        validate_prediction_data(df)

        st.success("Input data validated successfully.")

        st.subheader("Forecast Input Preview")

        st.dataframe(df, use_container_width=True)

        if st.button("Generate Budget Execution Predictions",
                     type="primary"):

            with st.spinner("Running prediction model..."):

                results = predict_execution(df)

            st.success("Predictions generated successfully.")

            st.subheader("Prediction Results")

            st.dataframe(
                results,
                use_container_width=True
            )

            average_prediction = (
                results["predicted_execution_rate_pct"].mean()
            )

            st.metric(
                "Average Predicted Execution Rate",
                f"{average_prediction:.2f}%"
            )

            st.subheader("Departmental Forecast")

            chart_data = results.set_index("department")[
                "predicted_execution_rate_pct"
            ]

            st.bar_chart(chart_data)

            st.markdown("---")

            st.subheader("Download Forecast Reports")

            col1, col2 = st.columns(2)

            with col1:
                excel_report = generate_excel_report(results)

                st.download_button(
                    "Download Excel Report",
                    data=excel_report,
                    file_name="kitui_budget_forecast.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            with col2:
                pdf_report = generate_pdf_report(results)

                st.download_button(
                    "Download PDF Report",
                    data=pdf_report,
                    file_name="kitui_budget_forecast.pdf",
                    mime="application/pdf"
                )

    except Exception as e:
        st.error(f"Prediction process failed: {e}")

else:
    st.info("Upload a valid forecast input dataset to begin.")
