import streamlit as st
import pandas as pd

golf_scores = pd.read_csv('Golf Scores.csv')

st.title("Recent Scores")

st.dataframe(golf_scores.sort_values('Date', ascending = False)
