
import json
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

with open("tickets.json", "r") as file:
    tickets = json.load(file)

results = []

for ticket in tickets:

    prompt = f"""
    Classify this customer support ticket.

    Customer message: {ticket['message']}

    Return ONLY valid JSON in this format:
    {{
        "category": "Payment, Technical, Account, Refund, or General",
        "priority": "High, Medium, or Low",
        "support_team": "Billing, Technical, Account Support, or Customer Support",
        "explanation": "Short explanation"
    }}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    classification = json.loads(response.text)

    result = {
        "ticket_id": ticket["id"],
        "message": ticket["message"],
        **classification
    }

    results.append(result)

    print(json.dumps(result, indent=4))

with open("classified_tickets.json", "w") as file:
    json.dump(results, file, indent=4)

print("\nAll tickets classified successfully!")
print("Results saved in classified_tickets.json")
