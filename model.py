from google import genai
import os

client = genai.Client(api_key="GOOGLE_API_KEY")

response = client.models.generate_content(
    model="gemini-1.5-flash-latest",
    contents="Hello"
)

print(response.text)