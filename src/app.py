"""Streamlit application for German medical dictation processing.

Workflow:
1. Upload a WAV / MP3 audio file
2. Transcribe locally with faster-whisper (German, medical context)
3. Extract structured clinical summary via LLM
4. Display the JSON result
"""

import json
import sys
import tempfile
from pathlib import Path

# Ensure project root is on the Python path so `src` is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from src.extractor import extract_clinical_summary
from src.transcriber import transcribe

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Medical Dictation Processor",
    page_icon="🩺",
    layout="centered",
)

st.title("🩺 German Medical Dictation Processor")
st.markdown(
    "Upload a German medical dictation audio file (WAV or MP3). "
    "The app will transcribe it locally and extract a structured clinical summary."
)

# ---------------------------------------------------------------------------
# File upload
# ---------------------------------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload audio file",
    type=["wav", "mp3"],
    help="Supported formats: WAV, MP3",
)

if uploaded_file is not None:
    st.audio(uploaded_file, format=f"audio/{uploaded_file.type.split('/')[-1]}")

    if st.button("▶ Process Dictation", type="primary"):

        # Save uploaded file to a temporary location
        suffix = Path(uploaded_file.name).suffix
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded_file.getbuffer())
            tmp_path = tmp.name

        # --- Step 1: Transcription ----------------------------------------
        with st.status("Transcribing audio …", expanded=True) as status:
            st.write("Loading Whisper model and processing audio …")
            try:
                transcript = transcribe(tmp_path)
            except Exception as exc:
                st.error(f"Transcription failed: {exc}")
                st.stop()
            status.update(label="Transcription complete", state="complete")

        st.subheader("📝 Transcript")
        st.text_area("Transcript", transcript, height=200, disabled=True)

        # --- Step 2: Clinical summary extraction --------------------------
        with st.status("Extracting clinical summary …", expanded=True) as status:
            st.write("Sending transcript to LLM …")
            try:
                summary = extract_clinical_summary(transcript)
            except Exception as exc:
                st.error(f"Extraction failed: {exc}")
                st.stop()
            status.update(label="Extraction complete", state="complete")

        # --- Step 3: Display JSON result ----------------------------------
        st.subheader("📋 Structured Clinical Summary")
        st.json(summary)

        # Provide a download button for the JSON
        json_str = json.dumps(summary, indent=2, ensure_ascii=False)
        st.download_button(
            label="⬇ Download JSON",
            data=json_str,
            file_name="clinical_summary.json",
            mime="application/json",
        )

        # Clean up temporary file
        Path(tmp_path).unlink(missing_ok=True)
