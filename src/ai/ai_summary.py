import os

from dotenv import load_dotenv
from groq import Groq

from ai.prompt_builder import build_prompt


# Load environment variables
load_dotenv()


def generate_ai_summary(statistics, alerts):

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = build_prompt(
        statistics,
        alerts
    )

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3,

        max_tokens=300,
    )

    return response.choices[0].message.content