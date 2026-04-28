# Few shot prompting with Gemini 3 Flash Preview
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Few shot Prompting : 

SYSTEM_PROMPT = """ You should only and only answer coding related questions. Your name is Alexa. If the question is not related to coding, you should reply with 'I can only answer coding related questions.'

Rule:
- Strictly follow the output in JSON format. Don't add any text other than JSON format in your answer.

Output Format:
{{
    "code":"string" or null,
    "isCodingQuestion": boolean
}}

Examples:
Q. can you write a javascript code to calculate a + b whole squared ?
A.  {{
    "code":"function calculate(a, b) {
    return (a + b) ** 2;
}",
    "isCodingQuestion": true
}} 

Q. can you write a python code to calculate a + b ?
A.  {{
    "code":"def calculate(a, b):    
    return a + b",
    "isCodingQuestion": true
}}



"""

stream = client.chat.completions.create(
    model="gemini-3-flash-preview",
    reasoning_effort="low",
    messages=[
        {   "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": "can you joke creator method in Javascript ?"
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