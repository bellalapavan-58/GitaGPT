# GitaGPT
Bhagavad Gita–grounded LLM assistant using RAG
🕉️ GitaGPT — Bhagavad Gita–Grounded AI Assistant

GitaGPT is a production-style LLM-powered conversational assistant that provides Bhagavad Gita–grounded guidance in the voice of Lord Krishna.
The system is built using Retrieval-Augmented Generation (RAG) to strictly prevent hallucinations and ensure responses are based only on authentic Gita verses.

✨ Key Features :-
🧠 RAG-based architecture to prevent hallucinations
📖 Answers grounded strictly in Bhagavad Gita verses
🕉️ Calm, Krishna-style spiritual guidance
🔍 Semantic search using embeddings + FAISS
📌 Automatic chapter & verse citations
⚡ FastAPI backend for production-ready inference
💬 ChatGPT-like UI built with Streamlit

🏗️ System Architecture:-
User Question
     ↓
Embedding (OpenAI)
     ↓
FAISS Vector Search
     ↓
Relevant Gita Verses
     ↓
LLM (Krishna Prompt + Context)

🧑‍💻 Tech Stack
Layer	           -  Technology
Language Model	   OpenAI GPT
Embeddings	       OpenAI Embeddings
Vector Database  	 FAISS
RAG Framework	     LangChain
Backend API	       FastAPI
Frontend UI	       Streamlit
Language	         Python

📂 Project Structure :-
GitaGPT/
├── backend/
│   ├── ingest.py          # Creates embeddings & FAISS index
│   ├── retrieval.py       # Semantic search
│   ├── prompt.py          # Krishna-style system prompt
│   ├── answer.py          # LLM answer generation
│   ├── api.py             # FastAPI backend
│
├── ui/
│   └── app.py             # Streamlit chat UI
│
├── data/
│   └── gita.txt           # Bhagavad Gita verses
│
├── embeddings/
│   └── faiss_index/       # FAISS vector store
│
├── requirements.txt
├── .env                   # OpenAI API key
└── README.md

🚀 How It Works :-
1) Bhagavad Gita verses are chunked and converted into embeddings
2) Embeddings are stored in a FAISS vector database
3) User queries are semantically matched against verses
4) Only retrieved verses are passed to the LLM
5) A strict Krishna-style prompt enforces:
   -No hallucinations
   -Verse-only grounding
   -Chapter & verse citations
6) Responses are delivered via API and displayed in a chat UI

🛑 Hallucination Control :-
- LLM never sees external knowledge
- Answers are generated only from retrieved verses
- If no relevant verse is found, the assistant explicitly says so
- Prompt enforces citation discipline

▶️ How to Run Locally
1️⃣ Create virtual environment 
python -m venv venv
venv\Scripts\activate
2️⃣ Install dependencies
pip install -r requirements.txt
3️⃣ Add OpenAI API key
Create .env file:
OPENAI_API_KEY=your_api_key_here
4️⃣ Create embeddings
cd backend
python ingest.py
5️⃣ Start backend
uvicorn api:app --reload
6️⃣ Start UI
cd ui
streamlit run app.py

🎯 Use Cases
- Spiritual guidance chatbot
- Hallucination-safe LLM applications
- RAG-based AI systems
- Educational and religious AI tools

🧠 Learnings
- Practical implementation of RAG
- Embeddings and vector search
- Prompt engineering for controlled outputs
- Production-ready API design
- Full-stack LLM application development

📌 Disclaimer

This project is intended for educational and research purposes only.
All Bhagavad Gita verses belong to their respective sources.

⭐ If you like this project, give it a star!

     ↓
Grounded Answer with Citations
