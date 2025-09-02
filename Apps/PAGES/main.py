import streamlit as st
# Define the pages
page_1 = st.Page("page_1.py", title="Education",icon="📚")
page_2 = st.Page("page_2.py", title="Q&A", icon="💬")
page_3 = st.Page("page_3.py", title="ASR", icon="🎤")
page_4 = st.Page("page_4.py", title="DATA",icon="📊")
page_5 = st.Page("page_5.py", title="Contact Manager", icon="📇")

# Set up navigation
pg = st.navigation([page_1, page_2, page_3,page_4, page_5])

# Run the selected page
pg.run()