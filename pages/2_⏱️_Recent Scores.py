import streamlit as st
import pandas as pd

golf_scores = pd.read_csv('Golf Scores.csv')

golf_scores['Date'] = pd.to_datetime(golf_scores['Date'], format = '%d%m%Y')

st.title("Recent Scores")

st.dataframe(golf_scores.sort_values('Date', ascending = False))
