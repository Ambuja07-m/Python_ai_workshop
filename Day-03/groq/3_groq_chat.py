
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

# Create conversation history
messages = [
    {"role": "system", "content": tutor_rule}
]

# First question
messages.append({
    "role": "user",
    "content": "How do I loop through ['apple', 'milk', 'rice', 'maggi', 'mushroom', 'chat-masala']?"
})

response_1 = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages
)

answer_1 = response_1.choices[0].message.content
messages.append({"role": "assistant", "content": answer_1})

print("Chat Turn 1:")
print(answer_1)

# Follow-up question
messages.append({
    "role": "user",
    "content": "How do I print only items starting with 'm'?"
})

response_2 = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages
)

answer_2 = response_2.choices[0].message.content
print("\nChat Turn 2 (remembers Turn 1):")
print(answer_2)
