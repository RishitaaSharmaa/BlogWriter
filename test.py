import requests
import os

api_key = os.getenv("GROQ_API")  

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "meta-llama/llama-4-scout-17b-16e-instruct",  # pick a small Groq model
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say hello in one sentence."}
    ]
}

response = requests.post(
    "https://api.groq.com/openai/v1/chat/completions",
    headers=headers,
    json=data
)

print("Status Code:", response.status_code)
print("Response:", response.json())
