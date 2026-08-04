# 🌾 Farmer Schemes RAG Bot

A Retrieval-Augmented Generation (RAG) chatbot that provides information about Tamil Nadu Agricultural Farmer Schemes. The application scrapes scheme details from the TNAU website, converts them into vector embeddings using OpenAI, stores them in a FAISS vector database, and allows users to interact with the data through a Streamlit chatbot.

---

# 📌 Features

- 🌐 Web Scraping using Playwright
- 📄 Extract Farmer Scheme Details
- 📊 Convert HTML Tables to CSV
- 📑 Generate Text Documents for RAG
- 🧠 OpenAI Embeddings
- 🔍 FAISS Vector Database
- 🤖 LangChain LCEL Pipeline
- 💬 GPT-5.5 Chatbot
- 📈 LangSmith Tracing
- ⚡ FastAPI Backend
- 🎨 Streamlit Frontend
- 🚀 One-Click Project Launcher

---

# 🏗️ Architecture

```
                        User
                          │
                          ▼
                  Streamlit Frontend
                          │
                          ▼
                    FastAPI Backend
                          │
                          ▼
                    RAG Service Layer
                          │
                          ▼
                  LangChain LCEL Chain
                          │
        ┌─────────────────┴─────────────────┐
        ▼                                   ▼
   FAISS Retriever                  Prompt Template
        │                                   │
        └─────────────────┬─────────────────┘
                          ▼
                     GPT-5.5 Model
                          │
                          ▼
                     LangSmith Trace
                          │
                          ▼
                     Final Response
```

---

# 🛠️ Technology Stack

| Component | Technology |
|------------|------------|
| Language | Python 3.13+ |
| Web Scraping | Playwright |
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | OpenAI GPT-5.5 |
| Embeddings | OpenAI Embeddings |
| Vector Database | FAISS |
| Framework | LangChain |
| Monitoring | LangSmith |

---

# 📁 Project Structure

```
Farmer_Schemes_RAG/
│
├── backend/
│   │
│   ├── app/
│   │   │
│   │   ├── scraper/
│   │   │   ├── browser.py
│   │   │   └── scraper.py
│   │   │
│   │   ├── rag/
│   │   │   ├── chain.py
│   │   │   ├── chatbot.py
│   │   │   ├── prompt.py
│   │   │   ├── rag_service.py
│   │   │   ├── retriever.py
│   │   │   └── vector_store.py
│   │   │
│   │   ├── config.py
│   │   └── main.py
│   │
│   ├── data/
│   │   ├── raw/
│   │   ├── processed/
│   │   ├── rag/
│   │   └── faiss_db/
│   │
│   ├── .env
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   ├── requirements.txt
│   └── .streamlit/
│       └── config.toml
│
├── run_project.py
├── start.bat
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/<your-github-username>/Farmer_Schemes_RAG.git

cd Farmer_Schemes_RAG
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Backend Dependencies

```bash
cd backend

pip install -r requirements.txt
```

---

## Install Frontend Dependencies

```bash
cd ../frontend

pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file inside the backend folder.

```
OPENAI_API_KEY=your_openai_api_key

LANGCHAIN_API_KEY=your_langsmith_api_key

LANGCHAIN_TRACING_V2=true

LANGCHAIN_PROJECT=Farmer-Schemes-RAG
```

---

# 🚀 Running the Application

## Option 1 (Recommended)

Run the entire application with a single command.

```bash
python run_project.py
```

or

Double-click

```
start.bat
```

---

## Option 2

### Backend

```bash
cd backend

python -m uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend

python -m streamlit run app.py
```

---

# 📖 Workflow

```
Playwright

↓

Download HTML

↓

Extract Scheme Tables

↓

Create CSV

↓

Generate TXT Documents

↓

Create OpenAI Embeddings

↓

Store in FAISS

↓

Retriever

↓

GPT-5.5

↓

Answer User Query
```

---

# 💬 Sample Questions

- What subsidy is available under Agricultural Mechanisation Programme?

- Who should I contact for Agricultural Mechanisation Programme?

- Explain Land Development Scheme.

- Which districts are eligible?

- What is the phone number of the concerned officer?

---

# 📈 LangSmith

Every user request is automatically traced in LangSmith.

The trace includes:

- Retriever
- Prompt
- GPT Model
- Token Usage
- Latency
- Final Response

---

# 🎯 Future Enhancements

- Conversation Memory
- Source References
- Response Streaming
- Docker Support
- Cloud Deployment
- Authentication
- Hybrid Search

