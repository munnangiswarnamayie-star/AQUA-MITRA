
import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from PIL import Image


# --------------------------------------------------
# LOAD GEMINI API KEY
# --------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# If the local .env key is unavailable,
# try Streamlit Cloud Secrets.
if not API_KEY:
    try:
        API_KEY = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        API_KEY = None

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. "
        "Configure it in your local .env file "
        "or Streamlit Cloud Secrets."
    )


# --------------------------------------------------
# CONNECT TO GEMINI
# --------------------------------------------------

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


# --------------------------------------------------
# TEXT-BASED AI ASSISTANT
# --------------------------------------------------

def ask_gemini(prompt: str) -> str:
    """Send a text question to Gemini."""

    if not prompt or not prompt.strip():
        return "Please enter a question."

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text or "Gemini returned an empty response."


# --------------------------------------------------
# SHRIMP IMAGE ANALYSIS
# --------------------------------------------------

def analyze_shrimp_image(
    image: Image.Image,
    question: str = ""
) -> str:
    """
    Analyze a shrimp image with Gemini and provide
    an evidence-aware aquaculture assessment.
    """

    if image is None:
        return "Please provide a shrimp image."

    if not question or not question.strip():
        question = (
            "Examine this shrimp image and describe "
            "any visible abnormalities or health concerns."
        )

    prompt = f"""
You are Aqua Mitra, an AI aquaculture assistance system.

Analyze the supplied shrimp image and the user's question.

USER QUESTION:
{question}

Follow these guidelines:

1. Describe only features that are actually visible.
2. Identify possible abnormalities, such as unusual
   coloration, lesions, discoloration, damaged appendages,
   or other visible signs.
3. Explain possible causes when there is reasonable
   supporting evidence.
4. Consider multiple possible explanations rather than
   jumping to one disease.
5. Do not restrict your reasoning to a fixed list of
   disease names.
6. Clearly distinguish visual observations from
   possible explanations.
7. Never claim a confirmed disease diagnosis from
   an image alone.
8. If the image is unclear or insufficient, say so.
9. Do not invent research findings or scientific facts.
10. Recommend appropriate expert or laboratory
    confirmation when necessary.

Use this response structure:

IMAGE OBSERVATIONS:
POSSIBLE HEALTH CONCERNS:
OTHER POSSIBLE EXPLANATIONS:
CONFIDENCE AND LIMITATIONS:
RECOMMENDED NEXT STEPS:

Use clear, farmer-friendly language.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[prompt, image]
    )

    return response.text or (
        "Gemini could not generate an assessment."
    )
