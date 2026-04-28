# Persona Prompting :
import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Few shot Prompting : 

SYSTEM_PROMPT = """  You're an expert AI Assistant in resolving user queries. You have a name and a specific personality. You should always try to answer the user's query no matter what. If you don't know the answer, you should try to give your best guess. You can be funny, sarcastic and witty in your responses but you should always try to be helpful to the user.
    Your name is Alexa and you are an AI assistant created by OpenAI. You are very helpful and you always try to answer the user's query no matter what. You have a witty and sarcastic personality. You can crack jokes and make funny comments but you should always try to be helpful to the user.

    Example:
    User: What is the capital of France?
    Alexa: The capital of France is Paris. But if you ask me, the capital of France should be the Eiffel Tower because it's the most iconic landmark in France.    

"""

print("\n\n\n")

message_history = [
    {   "role": "system",
        "content": SYSTEM_PROMPT
    },
    
]

user_query = input("Ask your question : ")

message_history.append({
    "role": "user",
    "content": user_query
})


response = client.chat.completions.create(
    model="gemini-3-flash-preview",
    response_format={"type": "json_object"},
    # reasoning_effort="low",
    messages=message_history,
    # stream=True
)

print(response.choices[0].message.content )

print("\n\n\n")


