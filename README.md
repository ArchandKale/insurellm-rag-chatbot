🏢 Insurellm Expert Assistant (RAG Chatbot)

An end-to-end Retrieval-Augmented Generation (RAG) chatbot built for Insurellm, capable of answering company-specific questions using a private knowledge base.
The system includes document ingestion, chunking, embeddings, reranking, and a Gradio UI.

✨ Features

🔍 Semantic Search with RAG

🧠 Query Rewriting for Better Retrieval

📊 Chunk Reranking using LLM

🗂️ Persistent Vector Store (ChromaDB)

🧩 Structured Chunking with Headlines & Summaries

💬 Interactive Gradio Chat UI

⚡ Retry Logic with Exponential Backoff

🔒 Environment-based Configuration

🏗️ Architecture Overview
knowledge-base/
   ├── policies/
   ├── products/
   └── faq/

↓ Ingestion Pipeline

Markdown Docs
   → Chunking (LLM)
   → Embeddings (OpenAI)
   → ChromaDB (Persistent)

↓ Query Time

User Question
   → Query Rewrite
   → Vector Search
   → Reranking
   → Context Injection
   → Final Answer (LLM)

↓ UI

Gradio Chat Interface

📁 Project Structure
.
├── knowledge-base/          # Markdown source documents
│   ├── policies/
│   ├── products/
│   └── faq/
│
├── preprocessed_db/         # ChromaDB persistent storage
│
├── summaries/               # Optional generated summaries
│
├── pro_implementation/
│   ├── answer.py            # RAG pipeline & answer generation
│
├── ingestion.py             # Document chunking + embedding
├── app.py                   # Gradio UI
├── .env                     # API keys
├── README.md

⚙️ Tech Stack
Component	Tool
LLM (Answering)	Groq / OpenAI
LLM (Chunking)	OpenAI
Embeddings	text-embedding-3-large
Vector DB	ChromaDB
Reranking	LLM-based
UI	Gradio
Retries	Tenacity
Config	python-dotenv
🔐 Environment Variables

Create a .env file:

OPENAI_API_KEY=your_openai_key
GROQ_API_KEY=your_groq_key

📦 Installation
# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
# .venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt

📥 Step 1: Prepare Knowledge Base

Add your company documents as Markdown (.md) files inside:

knowledge-base/


Organize them by category (e.g., policies, products, faq).

🧠 Step 2: Ingest & Embed Documents

Run the ingestion pipeline:

python ingestion.py


This will:

Split documents into overlapping chunks

Generate headlines and summaries

Create embeddings

Store everything in ChromaDB

✅ Output:

Vectorstore created with XXX documents
Ingestion complete

💬 Step 3: Run the Chatbot UI
python app.py


Then open:

http://127.0.0.1:7861

🧪 How the RAG Pipeline Works

User Question

Query Rewrite (improves semantic search)

Vector Search (original + rewritten query)

Chunk Merge

LLM Reranking

Context Injection

Final Answer Generation

Only the top-K most relevant chunks are used to answer.

📌 Key Configuration Parameters
RETRIEVAL_K = 20   # Initial retrieval
FINAL_K = 10       # After reranking
AVERAGE_CHUNK_SIZE = 100
WORKERS = 3        # Ingestion multiprocessing

⚠️ Notes & Best Practices

If you hit rate limits:

WORKERS = 1


ChromaDB is persistent — re-ingestion replaces old data

Reranking improves accuracy but adds latency

Best used for closed-domain, company-specific knowledge

🚀 Possible Enhancements

Streaming responses

Source citation per sentence

Hybrid BM25 + Vector retrieval

Auth-protected UI

Deployment with Docker

Observability (Langfuse / OpenTelemetry)

🏁 Final Notes

This project demonstrates a production-grade RAG architecture suitable for:

Internal company assistants

Policy bots

Knowledge management systems

Enterprise AI copilots