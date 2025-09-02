import streamlit as st
#audio example
st.title("Audio Input Example")
audio_value = st.audio_input("Record a voice message")
if audio_value:
    st.audio(audio_value,autoplay=True, format="audio/wav",loop=True)

#camera example
st.title("Camera Input Example")
enable = st.checkbox("Enable camera")
picture = st.camera_input("Take a picture", disabled=not enable)
if picture:
    st.image(picture)

# text input example
st.title("Text Input Example")
text_value = st.text_input("Enter some text")
if text_value:  
    st.write(f"You entered: {text_value}")
# number input example
st.title("Number Input Example")
number_value = st.number_input("Enter a number", min_value=0, max_value=100, value=50)
if number_value:
    st.write(f"You entered: {number_value}")
# date input example
st.title("Date Input Example")
date_value = st.date_input("Select a date")
if date_value:
    st.write(f"You selected: {date_value}") 
# time input example


st.title("Time Input Example")
time_value = st.time_input("Select a time")

if time_value:
    st.write(f"You selected: {time_value}")