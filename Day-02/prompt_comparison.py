
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

message = "My payment was deducted but my order was not confirmed."

# Zero-shot Prompt
zero_shot_prompt = f"""
Classify this support ticket into Payment,
Technical, Account, Refund, or General.

Customer message: {message}

Return category and priority.
"""

# Few-shot Prompt
few_shot_prompt = f"""
Classify the support ticket using these examples.

Example 1:
Message: My refund is delayed.
Category: Refund
Priority: Medium

Example 2:
Message: My application is crashing.
Category: Technical
Priority: High

Example 3:
Message: I want to change my email.
Category: Account
Priority: Low

Now classify:

Customer message: {message}

Return category and priority.
"""

# Zero-shot response
zero_response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=zero_shot_prompt
)

# Few-shot response
few_response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=few_shot_prompt
)

print("\n===== ZERO-SHOT RESULT =====")
print(zero_response.text)

print("\n===== FEW-SHOT RESULT =====")
print(few_response.text)
