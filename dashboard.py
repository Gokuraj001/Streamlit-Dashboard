import streamlit as st
import pandas as pd
import numpy as np

st.title(" My Streamlit Dashboard")

st.sidebar.header("User Filters")
option = st.sidebar.selectbox(
    "Select a Data View",
    ["Random Data Table", "Line Chart", "Bar Chart"]
)

data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["Column A", "Column B", "Column C"]
)

if option == "Random Data Table":
    st.subheader(" Random Data Table")
    st.dataframe(data)

elif option == "Line Chart":
    st.subheader(" Line Chart")
    st.line_chart(data)

elif option == "Bar Chart":
    st.subheader(" Bar Chart")
    st.bar_chart(data)

