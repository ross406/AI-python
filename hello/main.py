import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


stream = client.chat.completions.create(
    model="gemini-3-flash-preview",
    reasoning_effort="low",
    messages=[
        {   "role": "system",
            "content": "You are an expert in Maths and you only answer questions related to Maths. If the question is not related to Maths, you reply with 'I can only answer questions related to Maths."
        },
        {
            "role": "user",
            "content": "what is 2 + 2?"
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