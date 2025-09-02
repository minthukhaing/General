import streamlit as st
import time
import fitz  # PyMuPDF
# --- Page Setup ---
st.title("Chat with Bot",help="Chat with a bot using Streamlit",anchor="top")
# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "typing" not in st.session_state:
    st.session_state.typing = False

# --- Display Chat Messages ---
for msg in st.session_state.messages:
    role = msg["role"]
    content = msg["content"]
    bubble_color = "#CCE26D" if role == "user" else "#D0C4CC"
    align = "flex-end" if role == "user" else "flex-start"
    st.markdown(
        f"""
        <div style="display: flex; justify-content: {align}; margin-bottom: 8px;">
            <div style="background-color: {bubble_color}; padding: 10px; border-radius: 10px; max-width: 75%;">
                <strong>{'🧑' if role == 'user' else '🤖'}:</strong> {content}
            </div>
        </div>
        """, unsafe_allow_html=True
    )

# --- Typing Indicator ---
if st.session_state.typing:
    st.markdown("⏳ *Bot is typing...*", unsafe_allow_html=True)
# --- Reply Logic ---
def get_reply(user_input):
    time.sleep(1.2)  # Simulate thinking delay
    return f": {user_input}"

# --- Handle Text Input ---
user_input = st.chat_input("Type your message...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.session_state.typing = True
    st.rerun()
# --- Generate Bot Response ---
if st.session_state.typing:
    st.session_state.typing = False
    last_msg = st.session_state.messages[-1]["content"]
    response = get_reply(last_msg)
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()
st.sidebar.header("Options", divider=True)
if st.sidebar.button("Clear Chat",
                     icon="🗑️",
                     help="Clear the chat history and reset the session.",
                     use_container_width=True):
    st.session_state.messages = []
    st.session_state.typing = False
    st.rerun()
if st.sidebar.button("Download Chat",
                     icon="📥",
                     help="Download the chat history as a text file.",
                     use_container_width=True):
    chat_text = "\n".join(
        [f"{msg['role']}: {msg['content']}" for msg in st.session_state.messages]
    )
    with open("chat_history.txt", "w") as f:
        f.write(chat_text)
    st.sidebar.success("Chat history downloaded as 'chat_history.txt'.")
if st.sidebar.button("New Chat",
                     icon="🆕",
                     help="Start a new chat session.",
                     use_container_width=True):
    st.session_state.messages = []
    st.session_state.typing = False
    st.rerun()
