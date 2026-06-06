from pypdf import PdfReader
from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
PROJECT_ID = os.getenv("PROJECT_ID")
URL = os.getenv("URL")

credentials = Credentials(
    url=URL,
    api_key=API_KEY
)

model = ModelInference(
    model_id="meta-llama/llama-3-3-70b-instruct",
    credentials=credentials,
    project_id=PROJECT_ID,
    validate=False
)


def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def ask_granite(text, instruction):
    prompt = f"""
{instruction}

CONTENT:
{text[:5000]}
"""

    response = model.generate_text(
    prompt=prompt,
    params={
        "max_new_tokens": 800,
        "min_new_tokens": 100,
        "temperature": 0.3
    }
)

    return response


def beginner_mode(text):
    instruction = """
Explain the content for a complete beginner.

Requirements:
- Use simple English
- Use bullet points
- Explain technical terms
- Give examples
- Do not talk like a chatbot
- Use headings
"""

    return ask_granite(text, instruction)


def intermediate_mode(text):
    instruction = """
Simplify the content.

Requirements:
- Keep important technical terms
- Use headings
- Use bullet points
- Organize information properly
- Do not start with greetings
- Do not say 'Let's talk about'
"""

    return ask_granite(text, instruction)


def exam_notes(text):
    instruction = """
Convert the content into exam notes.

Requirements:
- Use bullet points
- Use headings
- Include keywords
- Short and concise
- No introductions
- No explanations about note-taking
- Only provide notes
"""

    return ask_granite(text, instruction)


def five_mark_answer(text):
    instruction = """
Convert the content into a COMPLETE university 5-mark answer.

Rules:
- Introduction
- Explanation
- Conclusion
- At least 250 words
- Do not stop early
- Use proper paragraphs
"""
    return ask_granite(text, instruction)


def quiz_generator():
    instruction = """
Generate 10 MCQs.

Format:

1. Question

A) Option

B) Option

C) Option

D) Option

Answer: X

Generate all 10 questions completely.
"""

    return ask_granite(
        "Artificial Intelligence",
        instruction
    )