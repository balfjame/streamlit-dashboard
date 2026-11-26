import streamlit as st
import pandas as pd
import numpy as np

# 1. Page configuration
st.set_page_config(page_title="My Starter App", layout="wide")
st.title("Streamlit Starter Dashboard")

# 2. Sidebar widgets
st.sidebar.header("Controls")
user_name = st.sidebar.text_input("Your Name", "Andre")
num_points = st.sidebar.slider("Number of Data Points", min_value=10, max_value=100, value=30)
chart_type = st.sidebar.selectbox("Chart Type", ["Line Chart", "Bar Chart", "Area Chart"])

# 3. Greeting & Layout Columns
st.write(f"Welcome back, **{user_name}**! Adjust the controls in the sidebar to update the data below.")
col1, col2 = st.columns(2)

# Generate sample data
data = pd.DataFrame(
    np.random.randn(num_points, 3),
    columns=["Series A", "Series B", "Series C"]
)

# 4. Left Column: Interactive Chart
with col1:
    st.subheader(f"{chart_type} Preview")
    if chart_type == "Line Chart":
        st.line_chart(data)
    elif chart_type == "Bar Chart":
        st.bar_chart(data)
    else:
        st.area_chart(data)

# 5. Right Column: Data Table & Button
with col2:
    st.subheader("Raw Data Table")
    st.dataframe(data, width="stretch")
    if st.button("Regenerate Random Numbers"):
        st.toast("Data refreshed!")
