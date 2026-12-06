
from groq import Groq
import os

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Explain artificial intelligence in simple words"
        }
    ]
)

print(response.choices[0].message.content)
