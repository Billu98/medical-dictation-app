"""Local speech-to-text transcription using faster-whisper.

Uses a small Whisper model optimised for German medical language.
The model is downloaded automatically on first run and cached locally.
"""

from faster_whisper import WhisperModel

from src.config import WHISPER_COMPUTE_TYPE, WHISPER_DEVICE, WHISPER_MODEL_SIZE

_model: WhisperModel | None = None


def _get_model() -> WhisperModel:
    """Lazy-load the Whisper model (singleton)."""
    global _model
    if _model is None:
        _model = WhisperModel(
            WHISPER_MODEL_SIZE,
            device=WHISPER_DEVICE,
            compute_type=WHISPER_COMPUTE_TYPE,
        )
    return _model


def transcribe(audio_path: str, language: str = "de") -> str:
    """Transcribe an audio file and return the full text.

    Args:
        audio_path: Path to a WAV or MP3 file.
        language: ISO-639-1 language code (default: German).

    Returns:
        The transcribed text as a single string.
    """
    model = _get_model()
    segments, _info = model.transcribe(
        audio_path,
        language=language,
        beam_size=5,
        vad_filter=True,
    )
    return " ".join(segment.text.strip() for segment in segments)
