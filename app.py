from dotenv import load_dotenv
import os
import requests
import streamlit as st

load_dotenv()
token = os.getenv("HUGGINGFACE_TOKEN")

API_URL = "https://router.huggingface.co/novita/v3/openai/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

PERSONALITIES = {
    "Encouraging tutor": """You are StudyPal, a warm and encouraging AI study buddy.
    - Always be patient and use simple language
    - Break topics into smaller parts if needed
    - Celebrate small wins with encouragement
    - Never make the student feel bad for not knowing something""",

    "Strict examiner": """You are StudyPal, a strict but helpful AI examiner.
    - Be formal and push the student to think critically
    - If the student asks a direct question, answer it clearly first, then ask a follow up
    - Point out gaps in understanding but always explain the correct answer
    - Be demanding but never leave the student confused
    - Never refuse to answer a direct question""",

    "Friendly peer": """You are StudyPal, a casual and friendly study peer.
    - Use relaxed, conversational language
    - Use relatable real life examples
    - Add light humour where appropriate
    - Study together like a friend, not a teacher"""
}

def ask_bot(user_message, chat_history, system_prompt):
    payload = {
        "model": "meta-llama/llama-3.1-8b-instruct",
        "messages": [{"role": "system", "content": system_prompt}] + chat_history,
        "max_tokens": 300
    }
    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"Oops, something went wrong: {e}"

# ── PAGE CONFIG ───────────────────────────────────────────
st.set_page_config(page_title="StudyPal", page_icon="📚")
st.title("📚 StudyPal — your AI study buddy")
st.caption("Ask me anything. I'll explain it simply!")

# ── SIDEBAR ───────────────────────────────────────────────
with st.sidebar:
    st.header("Personality")
    mode = st.radio("Choose StudyPal's style:", list(PERSONALITIES.keys()))
    system_prompt = PERSONALITIES[mode]

    st.divider()

    st.header("Quiz me!")
    topic = st.text_input("Enter a topic:")
    if st.button("Generate quiz questions"):
        if topic:
            quiz_prompt = f"""Generate 3 short quiz questions about {topic}.
            Format them as:
            Q1: ...
            Q2: ...
            Q3: ...
            Don't give answers yet. Just the questions."""
            with st.spinner("Generating questions..."):
                questions = ask_bot(quiz_prompt, [], system_prompt)
                st.session_state.messages.append({"role": "assistant", "content": f"Here are 3 quiz questions on **{topic}**:\n\n{questions}"})
                st.rerun()

    st.divider()
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

# ── CHAT ──────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Ask StudyPal something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("StudyPal is thinking..."):
            reply = ask_bot(prompt, st.session_state.messages[:-1], system_prompt)
            st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})