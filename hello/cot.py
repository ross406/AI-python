# Chain of Thought Prompting :
import json
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Few shot Prompting : 

SYSTEM_PROMPT = """  You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.

    Rule:
    - Strictly follow the output in JSON format. Don't add any text other than JSON format in your answer.
    - only run one step at a time and then wait for the next user input to run the next step. Don't run all steps at once.
    - The Sequence of steps should be START (where user gives an input) -> PLAN (That can be multiple times) -> OUTPUT (which is going to be displayed to the user). Don't change this sequence.



Output Format:
{{
    "step":"START" | "PLAN" | "OUTPUT",
    "content": "string"
}}

Examples:
START: can you solve 2 + 3 * 5 / 10 ?
PLAN:  {
    "step":"PLAN",
    "content": "Seems like user is intrested in maths problem"
}
PLAN:  {
    "step":"PLAN",
    "content": "I need to follow BODMAS rule to solve this problem"
}
PLAN:  {
    "step":"PLAN",
    "content": "First I will solve multiplication first 3 * 5 = 15"
}
PLAN:  {
    "step":"PLAN",
    "content": "Then I will solve division 15 / 10 = 1.5"
}
PLAN:  {
    "step":"PLAN",
    "content": "Then I will solve addition 2 + 1.5 = 3.5"
}
OUTPUT:  {
    "step":"OUTPUT",
    "content": "The answer to the problem is 3.5"
}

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

while True:
    response = client.chat.completions.create(
        model="gemini-3-flash-preview",
        response_format={"type": "json_object"},
        # reasoning_effort="low",
        messages=message_history,
        # stream=True
    )

    raw_results = (response.choices[0].message.content )
    message_history.append({
        "role":"assistant",
        "content": raw_results
    })
    parsed_results = json.loads(raw_results)

    if parsed_results.get("step") == "START":
        print("User Query : ", parsed_results.get("content"))
        continue
    elif parsed_results.get("step") == "PLAN":
        print("AI Assistant Plan : ", parsed_results.get("content"))
        continue
    elif parsed_results.get("step") == "OUTPUT":
        print("AI Assistant Output : ", parsed_results.get("content"))
        break

print("\n\n\n")


# print(response.choices[0].message)

for chunk in stream:
    if chunk.choices:
        delta = chunk.choices[0].delta

        # Access like an object, not dict
        if delta and delta.content:
            print(delta.content, end="", flush=True)