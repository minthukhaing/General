import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode
import av
import queue
import speech_recognition as sr
from pydub import AudioSegment
import os
import uuid
import pandas as pd

st.set_page_config(page_title="🎤 Speech Recognition App", layout="centered")
st.title("🎤 Speech Recognition App")
st.markdown("Mic input or upload audio files, then transcribe and export results.")

# Language selection
st.sidebar.header("🗣️ Choose Language")
language_options = {
    "English (US)": "en-US",
    "Burmese (Myanmar)": "my-MM",
}
selected_label = st.sidebar.selectbox("ဘာသာစကား", list(language_options.keys()))
selected_lang = language_options[selected_label]

# --- Mic input section ---
st.text("🎙️ Microphone Input")
audio_queue = queue.Queue()
recognizer = sr.Recognizer()
class AudioProcessor:
    def recv(self, frame: av.AudioFrame) -> av.AudioFrame:
        audio = frame.to_ndarray().flatten().tobytes()
        audio_queue.put(audio)
        return frame
webrtc_streamer(
    key="mic",
    mode=WebRtcMode.SENDONLY,
    audio_receiver_size=1024,
    media_stream_constraints={"audio": True, "video": False},
    audio_frame_callback=AudioProcessor().recv,
)
mic_transcription = ""
if st.button("🎧 Transcribe Microphone"):
    st.info("⏳ Transcribing microphone input...")
    audio_data = b''.join(list(audio_queue.queue))
    audio_queue.queue.clear()
    if audio_data:
        audio_segment = AudioSegment(
            data=audio_data,
            sample_width=2,
            frame_rate=48000,
            channels=1
        )
        audio_segment.export("mic_temp.wav", format="wav")
        with sr.AudioFile("mic_temp.wav") as source:
            mic_audio = recognizer.record(source)
            try:
                mic_transcription = recognizer.recognize_google(mic_audio, language=selected_lang)
                st.success("📝 Microphone Transcription:")
                st.write(mic_transcription)
            except sr.UnknownValueError:
                st.error("❌ Couldn't understand microphone audio.")
            except sr.RequestError as e:
                st.error(f"API error: {e}")
        os.remove("mic_temp.wav")
    else:
        st.warning("⚠️ No microphone audio detected.")

# --- File upload section ---
st.text("📁 Upload Audio File (.wav / .mp3)")
uploaded_file = st.file_uploader("Upload a .wav or .mp3 audio file", type=["wav", "mp3"])
file_transcription = ""
if uploaded_file:
    st.audio(uploaded_file, format="audio/wav")
    file_ext = uploaded_file.name.split('.')[-1]
    temp_filename = f"upload_{uuid.uuid4()}.{file_ext}"
    with open(temp_filename, "wb") as f:
        f.write(uploaded_file.read())

    if file_ext == "mp3":
        audio = AudioSegment.from_mp3(temp_filename)
        wav_path = temp_filename.replace(".mp3", ".wav")
        audio.export(wav_path, format="wav")
    else:
        wav_path = temp_filename

    with sr.AudioFile(wav_path) as source:
        audio_data = recognizer.record(source)
        try:
            st.info("🔄 Transcribing uploaded audio...")
            file_transcription = recognizer.recognize_google(audio_data, language=selected_lang)
            st.success("📝 File Transcription:")
            st.write(file_transcription)
        except sr.UnknownValueError:
            st.error("❌ Could not understand uploaded audio.")
        except sr.RequestError as e:
            st.error(f"❌ Google API error: {e}")

    os.remove(temp_filename)
    if file_ext == "mp3":
        os.remove(wav_path)

# --- Export transcription as file ---

def generate_txt(text):
    return text.encode('utf-8')
def generate_csv(text):
    df = pd.DataFrame({"Transcription": [text]})
    return df.to_csv(index=False).encode('utf-8')
st.header("💾 Export Transcription")

final_text = mic_transcription + ("\n\n---\n\n" if mic_transcription and file_transcription else "") + file_transcription

if final_text.strip():
    export_format = st.radio("Choose export format:", ["Text (.txt)", "CSV (.csv)"])
    
    if export_format == "Text (.txt)":
        st.download_button(
            label="⬇️ Download Transcription as TXT",
            data=generate_txt(final_text),
            file_name="transcription.txt",
            mime="text/plain"
        )
    else:
        st.download_button(
            label="⬇️ Download Transcription as CSV",
            data=generate_csv(final_text),
            file_name="transcription.csv",
            mime="text/csv"
        )
else:
    st.info("Transcribe some audio first (mic or file) to enable export.")
