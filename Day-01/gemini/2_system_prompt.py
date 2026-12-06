
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="""
    You are a friendly Python teacher.
    Explain Python concepts in simple English.
    Give one example for every explanation.

    Question: What is Python?
    """
)

print(response.text)
