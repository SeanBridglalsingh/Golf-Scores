import streamlit as st
import pandas as pd

golf_scores = pd.read_csv('Golf Scores.csv')

golf_scores['Date'] = pd.to_datetime(golf_scores['Date'], dayfirst = True, errors = 'coerce').dt.date

# golf_scores.loc[golf_scores['Player'] == 'Par', 'Date'] = pd.Timestamp.today().strftime('%Y-%m-%d')
golf_scores.loc[golf_scores['Player'] == 'Par', 'Date'] = pd.Timestamp.today().dt.date

st.title("Recent Scores")

st.dataframe(golf_scores.sort_values('Date', ascending = False))
