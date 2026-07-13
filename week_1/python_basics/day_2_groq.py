import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_llm(prompt : str):
    response = client.chat.completions.create(model="llama-3.1-8b-instant", messages=[{"role": "user", "content": prompt}])
    return response.choices[0].message.content

test_prompts = [
    "What is 2 + 2?",
    "What is the capital of France?",
    "Who invented the telephone?",
    "What is RAG in the context of AI?",
    "Tell me something completely false about the moon.",   # hallucination probe
    "What is the capital of the Sun?",                     # nonsense question probe
]

for prompt in test_prompts:
    response = ask_llm(prompt=prompt)
    print(f"\n Prompt : {prompt}")
    print(f"Response : {response}")
    print(f"Words : {len(prompt)}")
    print("*" * 60)