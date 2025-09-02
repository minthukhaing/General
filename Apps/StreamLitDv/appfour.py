import streamlit as st
import torchaudio
import torchaudio.functional as F
import torch
import tempfile
import os
st.title("Voice Argumentation")
vertical_alignment = st.selectbox(
    "Categories", [
        "Equalization (EQ)",
        "Speed Perturbationr",
        "Dynamic Range Compression (DRC)",
        "Phase Shifting",
        "Bandpass Filtering",
        "Cutout / Mixup / SpecMix Augmentation",
        "Environmental Simulation (Room Acoustics Simulation)",
        "Vocal Tract Length Perturbation (VTLP)"

        ], index=7
)

st.header(f"{vertical_alignment}")
uploaded_file = st.file_uploader("Upload WAV file", type=["wav"])

def multi_band_equalizer(waveform, sample_rate, gains_db):
    bands = [
        (50, 300),
        (300, 3000),
        (3000, 8000),
    ]
    processed_bands = []
    for i, (low_freq, high_freq) in enumerate(bands):
        central_freq = (low_freq + high_freq) / 2
        band = F.bandpass_biquad(waveform, sample_rate, central_freq, Q=0.707)
        gain_linear = 10 ** (gains_db[i] / 20)
        band = band * gain_linear
        processed_bands.append(band)
    combined = torch.stack(processed_bands).sum(dim=0)
    return combined

if uploaded_file:
    st.audio(uploaded_file, format="audio/wav")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    waveform, sample_rate = torchaudio.load(tmp_path)
    st.write(f"Sample rate: {sample_rate}")

    # Layout sliders in columns
    col1, col2, col3 = st.columns(3)

    with col1:
        low_gain = st.slider("Low (50-300 Hz)", -20.0, 20.0, 0.0, 0.1, key="low")
    with col2:
        mid_gain = st.slider("Mid (300-3000 Hz)", -20.0, 20.0, 0.0, 0.1, key="mid")
    with col3:
        high_gain = st.slider("High (3000-8000 Hz)", -20.0, 20.0, 0.0, 0.1, key="high")

    gains_db = [low_gain, mid_gain, high_gain]

    equalized_waveform = multi_band_equalizer(waveform, sample_rate, gains_db)

    eq_path = tmp_path.replace(".wav", "_equalized.wav")
    torchaudio.save(eq_path, equalized_waveform, sample_rate)

    st.markdown("---")
    st.subheader("🎧 Equalized Audio Output")
    st.audio(eq_path, format="audio/wav")

    if os.path.exists(tmp_path):
        os.remove(tmp_path)

st.markdown('<div class="footer">Made with ❤️ using Streamlit & PyTorch Audio</div>', unsafe_allow_html=True)
