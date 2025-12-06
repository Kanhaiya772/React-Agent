# tools/summarizer.py
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

# We build the Azure endpoint URL manually (cleaner for httpx)
AZURE_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
AZURE_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")

# This creates the full REST URL we will call
AZURE_URL = f"{AZURE_ENDPOINT}openai/deployments/{AZURE_DEPLOYMENT}/chat/completions?api-version={AZURE_API_VERSION}"


async def summarize_text(text: str, max_length: int = 200):
    """
    Async summarizer using httpx (no requests used).

    Why we use async + httpx:
        - faster
        - non-blocking
        - modern, production-friendly
        - perfect for agent tool calls

    What happens if we don't use async:
        - agent freezes for each call
        - slow performance

    Alternatives:
        - aiohttp (also async)
        - using Azure SDK (less control)
    """

    prompt = f"Summarize the following text in about {max_length} characters:\n\n{text}"

    payload = {
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    headers = {
        "Content-Type": "application/json",
        "api-key": AZURE_API_KEY
    }

    # httpx AsyncClient for non-blocking calls
    async with httpx.AsyncClient(timeout=20.0) as client:
        response = await client.post(
            AZURE_URL,
            headers=headers,
            json=payload
        )

        data = response.json()

        # Extract the model's answer
        return data["choices"][0]["message"]["content"]
