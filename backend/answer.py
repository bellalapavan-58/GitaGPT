from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
from prompt import SYSTEM_PROMPT
from retrieval import retrieve_context

client = OpenAI()

def generate_answer(question: str) -> str:
    context = retrieve_context(question)

    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"""
Below are exact verses from the Bhagavad Gita.
Each verse already contains its Chapter and Verse number.
You must explicitly cite them in your answer.

Bhagavad Gita Verses:
{context}

Question:
{question}
"""
        }
    ],
    temperature=0.2
)


    return response.choices[0].message.content.strip()
