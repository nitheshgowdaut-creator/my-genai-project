import os
import base64
from io import BytesIO

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    try:
        import streamlit as st
        api_key = st.secrets.get("OPENAI_API_KEY")
    except Exception:
        api_key = None

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

if not MODEL:
    MODEL = "gpt-4.1-mini"
    client = OpenAI(api_key=api_key) if api_key else None

SYSTEM_PROMPT = """
You are KrishiMitra AI, a farming assistant for India.
Use simple, practical language and answer in the user's selected language.
Ask follow-up questions when crop, location, growth stage, or symptoms matter.
Do not invent current weather, scheme rules, deadlines, or benefit amounts.
Do not claim a plant disease diagnosis is certain from symptoms or an image.
Do not recommend unsafe pesticide use or unsupported doses.
For serious crop problems, recommend a qualified local agricultural expert.
"""

def ask_ai(question, language="English", image=None):
    if client is None:
        return ("AI service is not configured. Add OPENAI_API_KEY "
                "to your local .env file and restart the application.")

    try:
        content = [{
            "type": "input_text",
            "text": f"Preferred language: {language}\nQuestion: {question}"
        }]

        if image is not None:
            image_bytes = image.getvalue()
            encoded = base64.b64encode(image_bytes).decode("utf-8")
            content.append({
                "type": "input_image",
                "image_url": f"data:image/jpeg;base64,{encoded}"
            })

        response = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_PROMPT,
            input=[{"role": "user", "content": content}]
        )
        return response.output_text
    except Exception as exc:
        return f"Sorry, I could not get an AI response. Error: {exc}"
