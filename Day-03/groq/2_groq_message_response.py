
from groq import Groq
import os

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

# System instruction
tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

# First API call
response_1 = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": tutor_rule},
        {"role": "user", "content": "What is a Python list?"}
    ]
)

print("Call 1 (list):")
print(response_1.choices[0].message.content)
print("-" * 40)

# Second independent API call
response_2 = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": tutor_rule},
        {"role": "user", "content": "What is a Python dictionary?"}
    ]
)

print("Call 2 (dictionary - independent):")
print(response_2.choices[0].message.content)
print("-" * 40)
