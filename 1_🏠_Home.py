import streamlit as st

st.set_page_config(
    page_title = "Golf Scores",
    page_icon = "⛳"
)

st.image("golf banner.jpg", width = "stretch")

st.title("Latest Scores")

golf_scores = pd.read_csv('Golf Scores.csv')

golf_scores['Date'] = pd.to_datetime(golf_scores['Date'], dayfirst = True, errors = 'coerce')

golf_scores.loc[golf_scores['Player'] == 'Par', 'Date'] = pd.Timestamp.today().strftime('%Y-%m-%d')

golf_scores['Date'] = pd.to_datetime(golf_scores['Date']).dt.date

st.title("Recent Scores")

st.dataframe(golf_scores.sort_values('Date', ascending = False), hide_index = True)

