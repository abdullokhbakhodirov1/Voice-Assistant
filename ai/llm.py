from openai import OpenAI
from core.config import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

def get_ai_response(messages, language):
    system_prompt = {
        "role": "system",
        "content": f"Respond in {language}."
    }

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[system_prompt] + messages
    )
    return response.choices[0].message.content
