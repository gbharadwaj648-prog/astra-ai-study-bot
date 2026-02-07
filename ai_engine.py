import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Get OpenAI API key from .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_ai(question):

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",   # you can change model later
        messages=[
            {
                "role": "system",
                "content": "You are an Indian exam-focused tutor. Explain answers step by step in simple language based on NCERT style."
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
