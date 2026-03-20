import streamlit as st
import pandas as pd
from src.roi_calculator import roi_model

st.title("AI Smart Hospital Dashboard")

df = pd.read_csv("data/sample_hospital_data.csv")

reduction = st.slider("LOS Reduction %",0.1,0.5,0.25)

roi = roi_model(df,reduction)

st.write("ROI:",roi)
st.line_chart(df['los_days'])
