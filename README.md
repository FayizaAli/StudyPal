# 📚 StudyPal — AI Study Buddy Chatbot

An AI-powered chatbot that helps students learn and revise topics through conversation and quizzes. Built with Python, LLaMA 3.1, and Streamlit.

## Features

- 💬 Chat with an AI study buddy powered by LLaMA 3.1
- 🎭 3 switchable personality modes — Encouraging Tutor, Strict Examiner, Friendly Peer
- 🧠 Conversation memory — StudyPal remembers context across the chat
- 📝 Quiz generator — enter any topic and get 3 instant quiz questions
- 🔒 Secure API token handling with .env

## Technologies Used

- Python
- Streamlit
- HuggingFace Inference API (Novita provider)
- LLaMA 3.1 8B Instruct
- python-dotenv

## How to Run Locally

1. Clone the repository
   git clone https://github.com/FayizaAli/StudyPal.git

2. Install dependencies
   pip install -r requirements.txt

3. Create a .env file and add your HuggingFace token
   HUGGINGFACE_TOKEN=hf_yourtoken

4. Run the app
   streamlit run app.py

## What I Learned

- How to integrate a large language model (LLM) via API into a Python application
- Prompt engineering — using system prompts to shape AI personality and behaviour
- Building interactive web apps with Streamlit
- Secure handling of API keys using environment variables
- Debugging API errors and working with third party AI providers

## Project Status
Built as part of my AI/ML learning journey as a first year CSE student.