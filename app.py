
import streamlit as st

from config import APP_NAME, APP_VERSION, COUNTY_NAME

st.set_page_config(
    page_title=APP_NAME,
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Application styling
st.markdown("""
<style>
.main-header {
    font-size: 30px;
    font-weight: 700;
    color: #14532d;
}
.sub-header {
    color: #64748b;
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("KCBEMFS")
st.sidebar.caption("Budget Intelligence System")

st.sidebar.markdown("---")

st.sidebar.info(
    f"{COUNTY_NAME}\n\n"
    f"System Version: {APP_VERSION}"
)

# Main dashboard
st.markdown(
    f'<div class="main-header">{COUNTY_NAME}</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-header">'
    'Budget Execution Monitoring and Forecasting System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("---")

st.title("System Overview")

st.write(
    """
    Welcome to the Kitui County Budget Execution Monitoring
    and Forecasting System.

    This system supports quarterly financial performance
    monitoring, departmental budget execution forecasting,
    and financial reporting.
    """
)

# Summary metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Departments", "—")
col2.metric("Budget Allocation", "—")
col3.metric("Actual Execution", "—")
col4.metric("Forecast Execution", "—")

st.markdown("---")

st.subheader("System Modules")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📁 Budget Data")
    st.write("Upload and inspect quarterly departmental budget data.")

    st.markdown("### 🔮 Execution Prediction")
    st.write("Predict next-quarter budget execution rates.")

with col2:
    st.markdown("### 📊 Performance Dashboard")
    st.write("Monitor departmental and county financial performance.")

    st.markdown("### 📄 Reports")
    st.write("Generate downloadable quarterly PDF and Excel reports.")

st.markdown("---")

st.caption(
    "KCBEMFS | Kitui County Budget Execution Monitoring "
    "and Forecasting System"
)
