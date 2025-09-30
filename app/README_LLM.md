 LLM Course Chatbot

A chatbot API built using FastAPI and Google Gemini, enhanced with semantic search (RAG) from a pre-scraped course dataset.

This project allows users to input a query like "I want to learn AI for beginners" and get intelligent, semantically relevant course recommendations powered by Google Gemini and SentenceTransformers.

# Features

REST API built with FastAPI

Integrated with Google Gemini (Generative AI)

Semantic search (RAG) using SentenceTransformer + cosine similarity

Cleaned course dataset from web scraping

Context-aware chat prompt using most relevant courses

Ready for frontend or chatbot UI integration (e.g. Streamlit)

# Project Structure

llm_course_chatbot/
├── app/
│   ├── main.py                ← FastAPI API endpoints
│   ├── gemini_chatbot.py      ← Gemini prompt + API logic
│   ├── rag_helper.py          ← RAG logic (semantic similarity)
│   ├── data/
│   │   └── recommendations_all_combinations.json  ← course dataset
├── .env                       ← API key (DO NOT UPLOAD!)
├── requirements.txt
└── README.md

# Quick Start

1. Clone and Setup Environment

git clone https://github.com/yourusername/llm_course_chatbot.git
cd llm_course_chatbot

python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate

pip install -r requirements.txt

2. Add Your Gemini API Key

Buat file .env di root project:

GOOGLE_API_KEY=your_gemini_api_key_here

# Don't share this file or commit it to GitHub.

3. Run the App

uvicorn app.main:app --reload

Access Swagger UI at: http://localhost:8000/docs

4. Try the API

POST to /chat with JSON body:

{
  "message": "I want to learn AI as a beginner"
}

And get a smart reply from Gemini using the top 3 most relevant courses.

# Example Prompt Used

You are a course recommendation assistant.

Here are some relevant courses:
[Top 3 matched course descriptions from dataset]

User question: [your input]

# Tech Stack

FastAPI

Google Generative AI (Gemini)

Python-dotenv

Sentence Transformers (all-MiniLM-L6-v2)

Scikit-learn + NumPy

# Future Improvements

Add memory/chat history per user

Deploy backend to Render/Fly.io

Streamlit or Gradio interface for UI

Save logs of user queries and selected courses