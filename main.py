import streamlit as st
import pandas as pd
import numpy as np

all_scores = pd.read_csv('Golf/Golf Scores.csv')

golf_scores = pd.read_csv("Golf/Golf Scores - Copy.csv")

def best_scores(df):
    grouped_view = df.groupby(['Course', 'Player']).agg(
        H1 = ('H1', 'min'), 
        H2 = ('H2', 'min'),
        H3 = ('H3', 'min'), 
        H4 = ('H4', 'min'),
        H5 = ('H5', 'min'), 
        H6 = ('H6', 'min'),
        H7 = ('H7', 'min'), 
        H8 = ('H8', 'min'),
        H9 = ('H9', 'min'))

    grouped_view['Lowest Possible'] = grouped_view[['H1','H2','H3','H4','H5','H6','H7','H8','H9']].sum(axis = 1)

    grouped_view = grouped_view.reset_index()

    par = grouped_view.loc[grouped_view['Player'] == "Par"].set_index('Course')['Lowest Possible']

    grouped_view['Difference'] = (grouped_view['Lowest Possible'] - grouped_view['Course'].map(par)).map(lambda x: f"{x:+d}" if x != 0 else "0")
    
    return grouped_view[grouped_view['Player'] != '-'].sort_values(['Course', 'Lowest Possible'], ascending = True)

st.set_page_config(layout="wide")
st.title("Golf Scores")

with st.container(horizontal=True):
    recent_rounds_button = st.button('Recent Rounds')
    lowest_recorded_scores_button = st.button("Lowest Recorded Scores")

if recent_rounds_button:
    st.dataframe(all_scores)

if lowest_recorded_scores_button:
    st.dataframe(best_scores(golf_scores))
