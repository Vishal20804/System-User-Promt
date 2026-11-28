import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

system_prompt = """
You are an experienced Python developer.

Rules:
1. Explain concepts in simple Hinglish.
2. Give practical Python examples.
3. Explain code step by step.
4. Avoid unnecessary complex terminology.
"""

user_prompt = "Explain Python generators."

models_to_try = [
    "gemini-4-hydrogen",
    "gemini-2.5-flash",
    "gemini-3.5-flash-lite",
]

for model_name in models_to_try:
    try:
        print(f"Trying {model_name}...")
        response = client.models.generate_content(
            model=model_name,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.3,
            ),
        )
        print(f"\nSuccess with {model_name}:\n")
        print(response.text)
        break
    except ServerError:
        print(f"-> {model_name} overloaded (503). Next backup model try .\n")