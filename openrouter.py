import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def ask_ai(message: str, context: str) -> str:
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "mistralai/mistral-7b-instruct",
                "messages": [
                    {
                        "role": "system",
                        "content": context + "\nRespond conversationally and differently based on the question."
                    },
                    {"role": "user", "content": message},
                ],
                "temperature": 0.9,
                "top_p": 0.9,
            },
        )

        data = response.json()
        return data["choices"][0]["message"]["content"]

    except:
        return "AI service unavailable."