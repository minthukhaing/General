import streamlit as st
import streamlit.components.v1 as components

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "home"

# Sidebar navigation
st.sidebar.title("Title Navigation")
if st.sidebar.button("🏠 Home",use_container_width=True):
    st.session_state.page = "home"
if st.sidebar.button("📝 Form_ID",use_container_width=True):
    st.session_state.page = "form"
if st.sidebar.button("📊 DATA",use_container_width=True):
    st.session_state.page = "results"

# Render page content
if st.session_state.page == "home":

    st.title("📚 Useful Programming Resources")
    links = {
        "Python Official Docs": "https://docs.python.org/3/",
        "Streamlit": "https://streamlit.io",
        "Pandas": "https://pandas.pydata.org",
        "NumPy": "https://numpy.org",
        "Scikit-learn": "https://scikit-learn.org",
        "TensorFlow": "https://www.tensorflow.org",
        "PyTorch": "https://pytorch.org",
        "Kaggle": "https://www.kaggle.com",
        "W3Schools": "https://www.w3schools.com",
        "Real Python": "https://realpython.com"
    }

    # 🧭 Title
    

    # 🔽 Scrollable Button Panel
    link_html = "<div style='height:300px;overflow-y:auto;'>"
    for name, url in links.items():
        link_html += f"""
            <p>
                <button onclick="window.open('{url}', '_blank')" style="margin:5px;padding:10px 20px;font-size:16px;border:none;border-radius:6px;background-color:#4CAF50;color:white;cursor:pointer;">
                    ➡ {name}
                </button>
            </p>
        """
    link_html += "</div>"

    # ✅ Display with components.html
    components.html(link_html, height=320)

elif st.session_state.page == "form":
    st.title("📝 Fill out the form")

#End of Form Page------------------------------------------------------------
elif st.session_state.page == "results":
    st.title("📊 Results Page")
    st.write("Display results or processed data here.")
    st.markdown("""
    <style>
        body {
            background-color: #0f172a;
        }
        .login-box {
            background: linear-gradient(to bottom right, #1e293b, #0f172a);
            border: 2px solid #6366f1;
            border-radius: 15px;
            padding: 2rem;
            box-shadow: 0 0 20px #6366f1;
            color: white;
            max-width: 400px;
            margin: auto;
        }
        .stTextInput>div>div>input {
            background-color: #1e293b;
            border: 1px solid #6366f1;
            color: white;
        }
        .stButton>button {
            background-color: #6366f1;
            color: white;
            border-radius: 8px;
            padding: 0.5rem 1rem;
            border: none;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background-color: #4f46e5;
            box-shadow: 0 0 10px #6366f1;
        }
        .alt-login {
            display: flex;
            justify-content: space-between;
            margin-top: 1rem;
        }
        .alt-btn {
            padding: 0.5rem 1rem;
            border-radius: 8px;
            background-color: #1e293b;
            border: 1px solid #cbd5e1;
            color: white;
            cursor: pointer;
        }
        .alt-btn:hover {
            background-color: #334155;
        }
        .bottom-link {
            text-align: center;
            margin-top: 1rem;
        }
    </style>
""", unsafe_allow_html=True)

# Login Box UI
st.markdown('<div class="login-box">', unsafe_allow_html=True)
st.markdown("Sign in to continue")

email = st.text_input("Email", placeholder="your@email.com")
password = st.text_input("Password", type="password", placeholder="********")

col1, col2 = st.columns([1, 1])
with col2:
    st.markdown('<p style="text-align:right;"><a href="#" style="color:#6366f1;">Forgot Password?</a></p>', unsafe_allow_html=True)

st.button("Sign In")

st.markdown('<div class="bottom-link">Don’t have an account? <a href="#" style="color:#6366f1;">Sign Up</a></div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown('<div class="bottom-link">Or continue with</div>', unsafe_allow_html=True)

st.markdown("""
<div class="alt-login">
    <button class="alt-btn">🔵 Google</button>
    <button class="alt-btn">📘 Facebook</button>
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
