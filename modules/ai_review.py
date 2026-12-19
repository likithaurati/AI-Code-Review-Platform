
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

def review_code(code, language):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key or api_key == "YOUR_API_KEY_HERE":
        return "Gemini API key not found. Check your .env file."

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""
        Review this {language} code.

        Explain:
        1. Code explanation
        2. Errors
        3. Code quality
        4. Suggestions for improvement

        Code:
        {code}
        """

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"AI Review Error: {e}"
