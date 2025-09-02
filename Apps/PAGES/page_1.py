import streamlit as st
import streamlit.components.v1 as components


topics_with_links = {
    "ကျောင်းပညာရေး": {
        "ခေါင်းစဉ်": "📘 ကျောင်းပညာရေးဆိုင်ရာ ဝဘ်ဆိုဒ်များ",
        "links": {
            "C++": "https://cplusplus.com/articles/DEN36Up4/",
            "UNESCO Education": "https://www.unesco.org",
            "နိုင်ငံတကာပညာရေးအဖွဲ့": "https://www.uis.unesco.org"
        }
    },
    "နည်းပညာ": {
        "ခေါင်းစဉ်": "💻 နည်းပညာဆိုင်ရာ ဝဘ်ဆိုဒ်များ",
        "links": {
            "TechCrunch": "https://techcrunch.com",
            "Wired": "https://www.wired.com",
            "MIT Tech Review": "https://www.technologyreview.com"
        }
    }
}

# ✅ Initialize session_state with default topic if not set
if "selected_topic" not in st.session_state or st.session_state.selected_topic not in topics_with_links:
    st.session_state.selected_topic = list(topics_with_links.keys())[0]

# 🌟 Sidebar selectbox updates session state automatically
selected = st.sidebar.selectbox(
    "📚 Choose Topic Area",
    list(topics_with_links.keys()),
    index=list(topics_with_links.keys()).index(st.session_state.selected_topic),
)

# Update session state if selection changed
if selected != st.session_state.selected_topic:
    st.session_state.selected_topic = selected
    st.rerun()

# 🔗 Display topic links
topic_info = topics_with_links[st.session_state.selected_topic]
st.title(topic_info["ခေါင်းစဉ်"])

# Use components.html to ensure link opens in a new tab (reliable way)
for idx, (name, url) in enumerate(topic_info["links"].items()):
    button_html = f"""
        <button onclick="window.open('{url}', '_blank')" style="margin:5px;padding:10px 20px;font-size:16px;border:none;border-radius:6px;background-color:#4CAF50;color:white;cursor:pointer;">
            ➡ {name}
        </button>
    """
    components.html(button_html, height=60)
st.markdown("---")
middle_column, right = st.columns([10, 5])
# Optional Reset button
if right.button("🔄 Reset to Default"):
    st.session_state.selected_topic = list(topics_with_links.keys())[0]
    st.rerun()
if middle_column.button("📖 View All Topics"): 
    st.write("Available Topics:")
    for topic in topics_with_links.keys():
        st.write(f"- {topic}")
    st.stop()  # Stop further execution to avoid showing links again   
