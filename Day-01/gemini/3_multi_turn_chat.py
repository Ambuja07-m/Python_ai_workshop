
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

print("Gemini Multi-turn Chat")
print("Type 'exit' to stop chatting")

while True:
    message = input("\nYou: ")

    if message.lower() == "exit":
        print("Chat ended!")
        break

    response = chat.send_message(message)

    print("Gemini:", response.text)
