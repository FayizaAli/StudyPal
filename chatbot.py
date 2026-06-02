from dotenv import load_dotenv
import os
import requests

load_dotenv()
token = os.getenv("HUGGINGFACE_TOKEN")

API_URL = "https://router.huggingface.co/novita/v3/openai/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

SYSTEM_PROMPT = """You are StudyPal, a friendly and encouraging AI study buddy.
Your job is to help students understand topics clearly.
- Always be warm, patient, and use simple language
- If someone is confused, break the topic into smaller parts
- Celebrate small wins with encouragement
- Never make the student feel bad for not knowing something"""

chat_history = []

def ask_bot(user_message):
    chat_history.append({"role": "user", "content": user_message})

    payload = {
    "model": "meta-llama/llama-3.1-8b-instruct",
    "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + chat_history,
    "max_tokens": 300
}

    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload)
        response.raise_for_status()
        reply = response.json()["choices"][0]["message"]["content"].strip()
    except Exception as e:
        reply = f"Oops, something went wrong: {e}"
        print("Full error:", response.text)  # 👈 add this line

    chat_history.append({"role": "assistant", "content": reply})
    return reply

if __name__ == "__main__":
    print("StudyPal is ready! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        response = ask_bot(user_input)
        print(f"\nStudyPal: {response}\n")