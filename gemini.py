import os

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Read API Key
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Check your .env file.")

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def generate_response(prompt):
    """
    Sends a prompt to Gemini and returns the generated response.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        return response.text

    except Exception as e:
        return f"Error: {e}"