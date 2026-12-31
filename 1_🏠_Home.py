import streamlit as st
import pandas as pd
import numpy as np

golf_scores = pd.read_csv('Golf Scores.csv')
lowest_scores = golf_scores.copy()

st.set_page_config(
    page_title = "Golf Scores",
    page_icon = "⛳"
)

st.image(
    "golf banner.jpg", 
    width = "stretch"
)

st.sidebar.header("Select Table:")
selection = st.sidebar.pills( 
    "Select Table:",
    ['Latest Scores', 'Lowest Recorded Scores'], 
    selection_mode = "multi",
    label_visibility = "collapsed",
    default = ['Latest Scores', 'Lowest Recorded Scores']
)

st.sidebar.header("Filter Results:")
player = st.sidebar.multiselect(
    "Select Player:",
    options = golf_scores['Player'].unique(),
    default = golf_scores['Player'].unique()
)      

rows = st.sidebar.text_input(
    "Show Top Rows:",
    15
)

if not rows:
    rows = 0

if "Latest Scores" in selection:

    st.title("Latest Scores")
    
    golf_scores['Date'] = pd.to_datetime(
        golf_scores['Date'], 
        dayfirst = True, 
        errors = 'coerce')
    
    golf_scores.loc[golf_scores['Player'] == 'Par', 'Date'] = pd.Timestamp.today().strftime('%Y-%m-%d')
    
    golf_scores['Date'] = pd.to_datetime(golf_scores['Date']).dt.date
    
    golf_scores = golf_scores[golf_scores['Player'].isin(player)]
    
    golf_scores = golf_scores.sort_values('Date', ascending = False)

    st.dataframe(golf_scores.head(int(rows)), hide_index = True)

if "Lowest Recorded Scores" in selection:
    
    st.set_page_config(layout = "wide")
    st.title("Lowest Recorded Scores")
    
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
    
        grouped_view = grouped_view[grouped_view['Player'] != '-'].sort_values(['Course', 'Lowest Possible'], ascending = True)
        
        return grouped_view[grouped_view['Player'].isin(player)]
    
    lowest_scores = best_scores(lowest_scores)

    st.dataframe(lowest_scores.head(int(rows)), hide_index = True)
