import os

from dotenv import load_dotenv
from groq import Groq

from config import LLM_MODEL
from prompts.prompts import PROMPT_TEMPLATE



load_dotenv()

print(os.getenv("GROQ_API_KEY"))

def generate_answer(question, context):

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=question
    )

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
    