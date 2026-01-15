import streamlit as st

st.title("Smart City Stray Dog Control System")
st.write("Real-Time AI Detection Monitoring")

st.title("Dashboard Title")
st.subheader("Section Title")
st.text("Simple text")
st.write("Any content")

st.metric("New Alerts", 10, "+12%")
st.metric("Total Dogs Detected", 23, "+8%")
st.metric("High Priority", 6, "-5%")

col1, col2, col3 = st.columns(3)

col1.metric("New Alerts", 10)
col2.metric("Total Dogs", 23)
col3.metric("High Priority", 6)

import pandas as pd

url = "https://docs.google.com/spreadsheets/d/1pGer_WrN_qA8u7oJAnfaVRAbJVwvluQ_7HPvYNhgmXk/edit?usp=sharing"
data = pd.read_csv(url)

st.dataframe(data)
