import streamlit as st

golf_scores = pd.read_csv('Golf Scores.csv')

st.title("Recent Scores")

st.dataframe(golf_scores)
