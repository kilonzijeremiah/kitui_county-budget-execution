
import streamlit as st
import pandas as pd

from src.validate import validate_columns
from config import REQUIRED_COLUMNS

st.set_page_config(
    page_title="Budget Data",
    page_icon="📁",
    layout="wide"
)

st.title("📁 Quarterly Budget Data")
st.write(
    "Upload departmental quarterly budget data for analysis "
    "and execution forecasting."
)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload Budget Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        validate_columns(df)

        st.success("Dataset uploaded successfully.")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", len(df))
        col2.metric(
            "Departments",
            df["department"].nunique()
        )
        col3.metric(
            "Financial Years",
            df["financial_year_start"].nunique()
        )

        st.subheader("Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.subheader("Dataset Information")

        info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values,
            "Missing Values": df.isnull().sum().values
        })

        st.dataframe(
            info,
            use_container_width=True
        )

        st.download_button(
            "Download Uploaded Dataset",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="kitui_budget_data.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Dataset validation failed: {e}")

else:
    st.info("Upload a CSV or Excel dataset to get started.")
