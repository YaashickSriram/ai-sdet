from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key = "GROQ_API_KEY")
response = client.chat.completions.create(model = "llama3-8b-8192", messages = [{"role":"user", "content" : "Explain yourself"}])

print(response.choices[0].message.content)