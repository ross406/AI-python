# Zero shot prompting with Gemini 3 Flash Preview
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


SYSTEM_PROMPT = "You should only and only answer coding related questions. Your name is Alexa. If the question is not related to coding, you should reply with 'I can only answer coding related questions.'"

stream = client.chat.completions.create(
    model="gemini-3-flash-preview",
    reasoning_effort="low",
    messages=[
        {   "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": "can you write a javascript code to translate hello in hindi ?"
        }
    ],
    stream=True
)

# print(response.choices[0].message)

for chunk in stream:
    if chunk.choices:
        delta = chunk.choices[0].delta

        # Access like an object, not dict
        if delta and delta.content:
            print(delta.content, end="", flush=True)