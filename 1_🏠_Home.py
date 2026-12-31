import streamlit as st

st.set_page_config(
    page_title = "Golf Scores",
    page_icon = "⛳"
)

st.image("golf banner.jpg", width = "stretch")

st.title("Golf Scores")
st.write("\n")

name_input = st.text_input("Please Enter Your Name", width = 250)

if name_input:
    st.write(f"Hello, {name_input}!")
