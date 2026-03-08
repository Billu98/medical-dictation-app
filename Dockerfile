FROM python:3.12-slim

# Install system dependencies required by faster-whisper and audio processing
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy dependency file first for better Docker layer caching
COPY pyproject.toml .

# Install dependencies with uv
RUN uv sync --no-dev

# Copy application code
COPY .streamlit/ .streamlit/
COPY src/ src/

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Run the Streamlit app via uv
CMD ["uv", "run", "streamlit", "run", "src/app.py"]
