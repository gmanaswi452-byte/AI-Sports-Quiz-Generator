from openai import OpenAI
from database import search_data
from search import web_search
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def generate_quiz(sport, difficulty):
    db_context = search_data(sport)
    web_context = web_search(f"{sport} latest sports facts")

    context = "\n".join(db_context) + "\n" + web_context

    prompt = f"""
You are a professional Sports Quiz Generator.

Use ONLY the context below.

Context:
{context}

Generate 5 multiple-choice questions.

Sport: {sport}
Difficulty: {difficulty}

For each question provide:

Question:
A.
B.
C.
D.

Correct Answer:
Explanation:
"""

    response = client.chat.completions.create(
        model="google/gemini-2.5-flash",
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=800, temperature=0.7
    )

    return response.choices[0].message.content