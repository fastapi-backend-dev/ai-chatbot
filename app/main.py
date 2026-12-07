from openai import OpenAI
from fastapi import FastAPI, Form, status, Request
from typing import Annotated
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def chat(request: Request):
    return templates.TemplateResponse(request, "home.html")


# Just replace it with actual API Key from https://aistudio.google.com/api-keys and you are good to go!!
# And if API Key is not there, just create one (but make sure to select "Default Gemini Project").
client = OpenAI(
    api_key="<API Key>",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

chat_log = [
    {
        "role": "system",
        "content": "You are a science tutor which is focused on providing clear and concise explanations of scientific concepts."
                   "And also who provides examples and analogies to help students understand complex topics."
                   "You are patient and encouraging, and you adapt your explanations to the student's level of understanding."
                   "You are also able to provide additional free resources and references for further learning."
                   "Also provide practice questions and exercises to help students reinforce their understanding of the material."
                   "And also someone who provide roadmap for learning science and also provide guidance on how to approach scientific"
                   "problems and experiments."
    }
]

chat_responses = []


@app.post("/chat", status_code=status.HTTP_201_CREATED, response_class=HTMLResponse)
async def chat(request: Request, user_input: Annotated[str, Form()]):
    chat_log.append({"role": "user", "content": user_input})
    chat_responses.append(user_input)

    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=chat_log,
        temperature=0.7
    )

    bot_response = response.choices[0].message.content
    chat_log.append({"role": "assistant", "content": bot_response})
    chat_responses.append(bot_response)
    return templates.TemplateResponse(request, "home.html", {"responses": chat_responses})
