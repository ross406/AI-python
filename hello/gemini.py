from google import genai

client = genai.Client(
    api_key="AIzaSyAkZGXmf01iAqlqlM39jDHvzD9tNTffcrA"
)
response = client.models.generate_content(
    model="gemini-3-flash-preview", contents="Explain how AI works in a few words"
)
print(response.text)