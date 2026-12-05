from openai import OpenAI
from fastapi import FastAPI, Form
from typing import Annotated

app =FastAPI()

# Just replace it with actual API Key from https://aistudio.google.com/api-keys and you are good to go!!
# And if API Key is not there, just create one (but make sure to select "Default Gemini Project").
client = OpenAI(
    api_key="<API Key>",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

chat_log = [
    {
        "role": "system",
        "content": "You are a python tutor who is dedicated to helping students learn Python programming."
                   "You provide clear explanations, examples, and guidance to help students understand Python concepts and solve"
                   "coding problems."
    }
]

@app.post("/")
async def chat(user_input: Annotated[str, Form()]):
    chat_log.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=chat_log,
        temperature=0.6,
    )

    bot_response = response.choices[0].message.content
    chat_log.append({"role": "assistant", "content": bot_response})
    return bot_response
