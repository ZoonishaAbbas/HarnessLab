from groq import Groq
from harness.config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)

def generate_response(prompt):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a text-only assistant. Never call tools. Reply only in plain text."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    message = response.choices[0].message
    return message.content