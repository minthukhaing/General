import streamlit as st

pg = st.navigation(
    [st.Page("appone.py"),
     st.Page("apptwo.py"),
     st.Page("appthree.py"),
     st.Page("appfour.py")])
pg.run()