# 🩺 German Medical Dictation Processor

A Streamlit application that transcribes German medical dictation audio files and extracts structured clinical summaries using AI. It combines local speech-to-text (faster-whisper) with LLM-powered structured extraction (OpenAI GPT-4o-mini) to produce clean JSON output from raw audio.

## Features

- **Audio Upload** — Accepts WAV and MP3 files via a simple drag-and-drop UI
- **Local Transcription** — Uses [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (a CTranslate2-based Whisper implementation) for fast, accurate German speech-to-text — no audio data leaves your machine
- **Clinical Summary Extraction** — Sends the transcript to OpenAI's GPT-4o-mini with a structured prompt to extract medical information
- **JSON Output** — Returns a clean JSON object with: `patient_complaint`, `findings`, `diagnosis`, `next_steps`
- **Download** — One-click download of the structured JSON result

## Architecture

```
Audio File (WAV/MP3)
        │
        ▼
┌─────────────────────┐
│  faster-whisper      │  Local STT model (small, German-optimised)
│  Transcription       │
└────────┬────────────┘
         │ transcript (text)
         ▼
┌─────────────────────┐
│  OpenAI GPT-4o-mini │  Structured extraction via prompt
│  LLM Extraction     │
└────────┬────────────┘
         │ structured JSON
         ▼
┌─────────────────────┐
│  Streamlit UI       │  Display + download
└─────────────────────┘
```

## Demo & Sample Output

A demo audio file and its corresponding output are included in this repository so you can see exactly what the application produces:

- **[`demo_dictation.mp3`](demo_dictation.mp3)** — A sample German medical dictation generated with Google TTS (`generate_demo.py`). It describes a 54-year-old female patient presenting with headaches, dizziness, and elevated blood pressure.
- **[`clinical_summary.json`](clinical_summary.json)** — The structured JSON output produced by the app from the demo audio.

### Sample Output (`clinical_summary.json`)

```json
{
  "patient_complaint": "starke Kopfschmerzen und Schwindel, Übelkeit und gelegentliches Erbrechen",
  "findings": "erhöhter Blutdruck von 160 zu 95 mm, neurologische Untersuchung unauffällig, keine Nackensteifigkeit, Pupillen isokor und lichtreagibel",
  "diagnosis": "Verdacht auf hypertensive Krise",
  "next_steps": "Blutentnahme zur Bestimmung von Blutbild, Elektrolyten und Nierenwerten, EKG und gegebenenfalls CT des Schädels, medikamentöse Einstellung mit Amlodipin 5 mg einmal täglich, Wieder Vorstellung in einer Woche zur Blutdruckkontrolle"
}
```

### Generating Your Own Demo Audio

The `generate_demo.py` script creates a German medical dictation audio file using Google Text-to-Speech. This is useful for testing when you don't have a real dictation recording:

```bash
uv run python generate_demo.py
```

This produces `demo_dictation.mp3` which you can upload directly into the Streamlit app.

## Prerequisites

- **Python 3.10+**
- **[uv](https://docs.astral.sh/uv/)** — Python package manager (`pip install uv` if not installed)
- **FFmpeg** — Required by faster-whisper for audio decoding
- **OpenAI API Key** — For clinical summary extraction

### Install FFmpeg

- **macOS:** `brew install ffmpeg`
- **Ubuntu/Debian:** `sudo apt-get install ffmpeg`
- **Windows:** Download from [ffmpeg.org](https://ffmpeg.org/download.html) or `winget install ffmpeg`

## Setup — Local (uv)

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Billu98/medical-dictation-app.git
   cd medical-dictation-app
   ```

2. **Create your environment file:**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your OpenAI API key:

   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

3. **Install dependencies:**

   ```bash
   uv sync
   ```

4. **Run the application:**

   ```bash
   uv run streamlit run src/app.py
   ```

5. Open [http://localhost:8501](http://localhost:8501) in your browser.

## Setup — Docker

1. **Build the image:**

   ```bash
   docker build -t medical-dictation-app .
   ```

2. **Run the container:**

   ```bash
   docker run -p 8501:8501 -e OPENAI_API_KEY=sk-your-key-here medical-dictation-app
   ```

   Or use an env file:

   ```bash
   docker run -p 8501:8501 --env-file .env medical-dictation-app
   ```

3. Open [http://localhost:8501](http://localhost:8501) in your browser.

## Configuration

All settings can be controlled via environment variables (or `.env` file):

| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | — | **Required.** Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-4o-mini` | OpenAI model for extraction |
| `WHISPER_MODEL_SIZE` | `small` | Whisper model: `tiny`, `base`, `small`, `medium`, `large-v3` |
| `WHISPER_DEVICE` | `cpu` | Compute device: `cpu` or `cuda` |
| `WHISPER_COMPUTE_TYPE` | `int8` | Precision: `int8`, `float16`, `float32` |

## Project Structure

```
├── src/
│   ├── app.py              # Streamlit UI and main workflow
│   ├── transcriber.py      # Local Whisper transcription module
│   ├── extractor.py        # LLM-based clinical summary extraction
│   └── config.py           # Configuration and environment variable management
├── .streamlit/
│   └── config.toml         # Streamlit server settings
├── generate_demo.py        # Script to generate demo German medical dictation audio
├── demo_dictation.mp3      # Pre-generated demo audio file for testing
├── clinical_summary.json   # Sample structured output from the demo audio
├── pyproject.toml          # uv / Python project dependencies
├── uv.lock                 # Locked dependency versions for reproducible builds
├── Dockerfile              # Container build definition
├── .env.example            # Environment variable template
└── README.md
```

## Performance Notes

> **First run will be slower:** On the very first run, the application downloads the Whisper `small` model (~500 MB). This is a one-time download that gets cached locally. Subsequent runs will load the model from cache and process audio files within seconds.

- The `small` model provides a good balance between speed and accuracy for German medical language.
- For higher accuracy (at the cost of more memory and slower processing), set `WHISPER_MODEL_SIZE=medium` or `WHISPER_MODEL_SIZE=large-v3`.
- GPU acceleration is supported: set `WHISPER_DEVICE=cuda` and `WHISPER_COMPUTE_TYPE=float16` if you have a CUDA-capable GPU.

## Tech Stack

- **[Streamlit](https://streamlit.io/)** — Web UI framework
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** — CTranslate2-based Whisper for efficient local speech-to-text
- **[OpenAI API](https://platform.openai.com/)** — GPT-4o-mini for structured clinical data extraction
- **[uv](https://docs.astral.sh/uv/)** — Fast Python package manager
- **[Docker](https://www.docker.com/)** — Containerised deployment
