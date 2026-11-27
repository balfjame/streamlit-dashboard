import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Data Dashboard", layout="wide")
st.title("Interactive Data Dashboard")

# Sidebar file uploader
uploaded_file = st.sidebar.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Custom CSV loaded!")
else:
    st.info("Showing sample data. Upload a CSV in the sidebar to analyze your own dataset.")
    df = pd.DataFrame(
        np.random.randn(30, 3),
        columns=["Metric A", "Metric B", "Metric C"]
    )

# Top KPI summary row
kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Total Rows", f"{len(df):,}")
kpi2.metric("Total Columns", len(df.columns))
numeric_cols = df.select_dtypes(include="number").columns.tolist()
kpi3.metric("Numeric Fields", len(numeric_cols))

st.divider()

# Main layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("Data Preview")
    st.dataframe(df, width="stretch")

with col2:
    st.subheader("Trend Visualization")
    if numeric_cols:
        selected_col = st.selectbox("Choose a numeric column to plot", numeric_cols)
        st.line_chart(df[selected_col], width="stretch")
    else:
        st.warning("No numeric columns found to chart.")
