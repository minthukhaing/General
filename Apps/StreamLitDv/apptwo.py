import streamlit as st
from audio_recorder_streamlit import audio_recorder
col1, col2, col3 = st.columns(3)
with col1:
    st.write("Chat Input Example")
    st.balloons()
audio_bytes = audio_recorder(
    text="Click to record",
    icon_name="microphone",
    icon_size="2x",)
   
if audio_bytes:
    st.audio(audio_bytes, format="audio/wav")


with col2:
    st.write("File Input Example")
    st.snow()
    uploaded_file = st.file_uploader("Upload a file", type=["txt", "pdf", "docx"])
    if uploaded_file:
        st.write(f"File name: {uploaded_file.name}")
        st.download_button(
            label="Download File",
            data=uploaded_file.getvalue(),
            file_name=uploaded_file.name,
            mime=uploaded_file.type,
        )
with col3:
    st.write("Select Input Example")
    options = st.selectbox(
        "Choose an option",
        ["Option 1", "Option 2", "Option 3"],
        index=0,
    )
    st.write(f"You selected: {options}")
