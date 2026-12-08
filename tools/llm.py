from openai import OpenAI

from config.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_MODEL,
    validate_config
)

validate_config()

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


def generate_response(system_prompt, user_prompt):

    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
