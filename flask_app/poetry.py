import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_poem(theme, emotion, style, length):
    """
    Generates a poem using Google Gemini AI.
    """

    prompt = f"""
Write a {length} {style} poem about "{theme}".

Requirements:
- Emotion: {emotion}
- Make it creative and beautiful.
- Use vivid imagery.
- Keep the poem original.
- Return only the poem.
"""

    response = model.generate_content(prompt)

    return response.text