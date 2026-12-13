import os
import time
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

import streamlit as st

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = None

if not API_KEY:
    raise ValueError("Gemini API key not found. Please configure it.")

# Connect Gemini
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


# Gemini API with automatic retry
def ask_gemini(prompt):

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            return response.text

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < 2:
                    time.sleep(5)
                    continue

            return f"Gemini API Error: {e}"

    return "Gemini is temporarily unavailable. Please try again."


# Test Gemini connection
def test_gemini():

    response = ask_gemini(
        "Reply with exactly: StudyMate AI is ready!"
    )

    return response


# Identify topics
def identify_topics(study_material):

    prompt = f"""
    You are an educational AI tutor.

    Analyse the following study material.
    Identify all important topics covered.

    RULES:
    1. Only identify topics present in the material.
    2. Do not add outside knowledge.
    3. Avoid duplicate topics.
    4. Return a numbered list.
    5. If the material is insufficient, say so.

    STUDY MATERIAL:
    {study_material}
    """

    return ask_gemini(prompt)


# Generate questions in selected language
def generate_questions(study_material, topic, language="English"):

    prompt = f"""
    You are an educational AI tutor.

    Create 5 understanding-based questions about the selected topic.

    TOPIC:
    {topic}

    STUDY MATERIAL:
    {study_material}

    LANGUAGE:
    {language}

    RULES:
    1. Use ONLY information from the study material.
    2. Do not use outside knowledge.
    3. Test understanding, not just memorisation.
    4. Include why, how, explain, and what-if questions.
    5. Do not provide answers.
    6. Write all questions in the selected language.
    7. If the material does not contain enough information,
       clearly say so.

    Return the questions as a numbered list.
    """

    return ask_gemini(prompt)


# Evaluate answers in selected language
def evaluate_answer(
    study_material,
    question,
    student_answer,
    language="English"
):

    prompt = f"""
    You are a fair educational AI evaluator.

    Evaluate the student's answer using ONLY the study material.

    STUDY MATERIAL:
    {study_material}

    QUESTION:
    {question}

    STUDENT ANSWER:
    {student_answer}

    FEEDBACK LANGUAGE:
    {language}

    RULES:
    1. Give a score out of 10.
    2. Accept answers that express the correct meaning in different words.
    3. Identify what the student answered correctly.
    4. Explain what is missing or incorrect.
    5. Give suggestions for improvement.
    6. Support your evaluation with a direct quote from the study material.
    7. Never use outside knowledge to mark an answer wrong.
    8. If the material does not contain enough evidence,
       explain that the answer cannot be fully evaluated.
    9. Write all feedback in the selected language.
    10. Keep evidence quotes in their original language.

    Use this format:

    Score:
    Correct Points:
    Missing or Incorrect Points:
    Improvement Suggestions:
    Evidence from Study Material:
    """

    return ask_gemini(prompt)