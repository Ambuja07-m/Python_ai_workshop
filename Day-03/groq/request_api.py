
import requests
import os
import json

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {os.environ['GROQ_API_KEY']}",
    "Content-Type": "application/json"
}

payload = {
    "model": "openai/gpt-oss-120b",
    "messages": [
        {
            "role": "system",
            "content": "You are an AI tutor."
        },
        {
            "role": "user",
            "content": "Explain Transformer in simple terms."
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=120
)

print("HTTP Status Code:", response.status_code)

response.raise_for_status()

print(json.dumps(response.json(), indent=4))
