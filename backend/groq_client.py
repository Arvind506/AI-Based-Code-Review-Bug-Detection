"""
Small shared wrapper around the Groq API used by every AI-powered
feature (AI Review, Refactoring, Chatbot).

Centralizing the Groq client means the app degrades gracefully
with a clear message instead of crashing when GROQ_API_KEY
is not configured.

JSON mode is optional because AI Review requires JSON, while
Chatbot and Refactoring may require normal text responses.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Current Groq production model
DEFAULT_MODEL = "openai/gpt-oss-120b"


class GroqUnavailableError(Exception):
    """Raised when the Groq API key is not configured."""

    pass


def is_configured():
    """Return True when GROQ_API_KEY is available."""
    return bool(os.getenv("GROQ_API_KEY"))


def get_client():
    """
    Create and return a Groq client.

    Raises:
        GroqUnavailableError:
            If GROQ_API_KEY is not configured.
    """

    if not is_configured():
        raise GroqUnavailableError(
            "GROQ_API_KEY is not set. "
            "Add it to a .env file (see .env.example) "
            "to enable AI-powered features. "
            "Get a free key at https://console.groq.com/keys"
        )

    from groq import Groq

    return Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )


def chat(
    prompt,
    system=None,
    model=DEFAULT_MODEL,
    temperature=0.3,
    max_tokens=1500,
    json_mode=False,
):
    """
    Send a single-turn prompt to Groq and return the text response.

    Args:
        prompt: User prompt.
        system: Optional system instruction.
        model: Groq model to use.
        temperature: Response randomness.
        max_tokens: Maximum response tokens.
        json_mode: When True, request a JSON object response.

    Returns:
        The assistant's response as text.

    Raises:
        GroqUnavailableError:
            If GROQ_API_KEY is not configured.

        Exception:
            Any API error from Groq is re-raised so the caller
            can display the error.
    """

    client = get_client()

    messages = []

    if system:
        messages.append(
            {
                "role": "system",
                "content": system,
            }
        )

    messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    # Common request parameters
    request_params = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    # Enable JSON mode only when requested.
    # AI Review uses this; Chatbot/Refactoring can continue
    # receiving normal text responses.
    if json_mode:
        request_params["response_format"] = {
            "type": "json_object"
        }

    response = client.chat.completions.create(
        **request_params
    )

    return response.choices[0].message.content
