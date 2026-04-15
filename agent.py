import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_email(recipient, purpose, tone):

    prompt = f"""
You are a professional email assistant.

Write an email with the following:
Recipient: {recipient}
Purpose: {purpose}
Tone: {tone}

Return format:

SUBJECT: <subject line>
BODY:
<email body>
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()
    return result["response"]