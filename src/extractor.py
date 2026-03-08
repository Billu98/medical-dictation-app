"""Clinical summary extraction via OpenAI LLM.

Sends the transcript to an LLM with a structured prompt and returns
a JSON object containing: patient_complaint, findings, diagnosis, next_steps.
"""

import json

from openai import OpenAI

from src.config import OPENAI_API_KEY, OPENAI_MODEL

SYSTEM_PROMPT = """\
You are a medical documentation assistant. You will receive a German medical \
dictation transcript. Extract a structured clinical summary and return it as \
valid JSON with exactly these keys (all values in German):

{
  "patient_complaint": "...",
  "findings": "...",
  "diagnosis": "...",
  "next_steps": "..."
}

Rules:
- If a field cannot be determined from the transcript, set its value to null.
- Do NOT add any keys beyond the four listed above.
- Respond ONLY with the JSON object, no extra text.
"""


def extract_clinical_summary(transcript: str) -> dict:
    """Send the transcript to the LLM and return structured JSON.

    Args:
        transcript: The German medical dictation text.

    Returns:
        A dict with keys: patient_complaint, findings, diagnosis, next_steps.

    Raises:
        ValueError: If the API key is missing or the response is not valid JSON.
    """
    if not OPENAI_API_KEY:
        raise ValueError(
            "OPENAI_API_KEY is not set. "
            "Please add it to your .env file or environment variables."
        )

    client = OpenAI(api_key=OPENAI_API_KEY)

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": transcript},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content
    try:
        return json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError(f"LLM returned invalid JSON: {content}") from exc
