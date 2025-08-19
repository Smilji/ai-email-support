import os
from dotenv import load_dotenv
import openai

# Load variables from .env
load_dotenv()

# Get API key from environment variable
api_key = os.getenv('OPENAI_API_KEY')  # <-- define api_key
print("API KEY:", api_key) # Debugging line to check if API key is loaded
client = openai.OpenAI(api_key=api_key)  # <-- use api_key

def classify_and_reply(email_text):
    prompt = f"""
You are a helpful customer support assistant.

1. Classify this email into one of these categories: Complaint, Question, Feedback, Other.
2. Write a short, polite, and professional reply to the email.

Email:
{email_text}

Format your response like this:
Category: <category>
Reply: <reply>
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=300,
    )

    # Defensive check for None
    try:
        content = response.choices[0].message.content
        if content is None:
            return "Error: No content returned from OpenAI API."
        return content.strip()
    except (AttributeError, IndexError, KeyError) as e:
        return f"Error: Unexpected response format from OpenAI API. Details: {e}"