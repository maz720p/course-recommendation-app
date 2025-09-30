
# Course Recommendation Chatbot (LLM + RAG)

A conversational chatbot that recommends online courses using Retrieval-Augmented Generation (RAG) powered by Google's Gemini API. It utilizes a locally embedded course dataset and serves responses via a FastAPI backend with an interactive UI built using Streamlit.

## Features

- Chatbot powered by Gemini Pro
- Retrieval-Augmented Generation using SentenceTransformer
- Semantic search based on user queries
- Uses local JSON course data (scraped & preprocessed)
- Cached vector embeddings to boost performance
- REST API with FastAPI and an interactive Streamlit interface

## Folder Structure

```
llm_course_chatbot/
├── app/
│   ├── main.py                 # FastAPI app
│   ├── gemini_chatbot.py       # Gemini chat logic with RAG
│   ├── rag_helper.py           # RAG logic (context retrieval)
│   ├── data/
│   │   └── recommendations_all_combinations.json  # Preprocessed course data
│   └── embeddings/
│       └── index.pkl           # Cached embedding vectors
├── chatbot_ui/
│   └── chatbot_ui.py           # Streamlit chatbot interface
├── .env                        # Contains your Gemini API key (DO NOT COMMIT)
├── requirements.txt
└── README.md
```

## How to Run

### 1. Clone this repo and set up virtual environment

```bash
git clone https://github.com/yourusername/llm_course_chatbot.git
cd llm_course_chatbot
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your Gemini API key to `.env`

```
GEMINI_API_KEY=your_gemini_api_key_here
```

### 4. Run FastAPI backend

```bash
uvicorn app.main:app --reload
```

Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to test the API.

### 5. Run Streamlit UI

```bash
cd chatbot_ui
streamlit run chatbot_ui.py
```

## How It Works

1. User sends a question
2. The system uses `rag_helper.py` to:
   - Load local JSON course data
   - Encode all course summaries into vector embeddings (cached)
   - Encode user query and compare similarity using cosine similarity
   - Retrieve top-k most relevant course info
3. Context is inserted into the prompt
4. Gemini API generates an answer based on the context
5. Result is returned via `/chat` endpoint and shown in the UI

## Requirements

- Python 3.9+
- sentence-transformers
- scikit-learn
- fastapi, uvicorn
- google-generativeai
- streamlit
- python-dotenv

## Notes

- Make sure `.env` is in your `.gitignore`
- Do not commit your API keys or sensitive data
