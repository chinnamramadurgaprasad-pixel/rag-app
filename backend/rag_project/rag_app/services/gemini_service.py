import os
from dotenv import load_dotenv
from google.genai import Client

# Load env
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY missing")

client = Client(api_key=API_KEY)

def generate_answer(query, context):
    try:
        prompt = f"""
        Answer the question using the context below.

        Context:
        {context}

        Question:
        {query}
        """
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"[Gemini Error] {e}")
        return "Error generating answer"