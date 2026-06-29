# 🤖 IndusMind – Industrial AI Assistant

## 📌 Overview

**IndusMind** is an AI-powered Industrial Knowledge Assistant built using **FastAPI**, **MongoDB**, **ChromaDB**, **Sentence Transformers**, **EasyOCR**, and **Groq Llama 3.3**.

The system allows users to upload industrial documents (PDF, DOCX, Excel, Images), automatically extracts their contents, converts them into vector embeddings, stores them in a vector database, and enables users to ask natural language questions using Retrieval-Augmented Generation (RAG).

Unlike a traditional chatbot, IndusMind answers questions only from the uploaded documents while maintaining conversational memory across a chat session.

---

# ✨ Features

* 📄 PDF Parsing
* 📝 DOCX Parsing
* 📊 Excel Parsing
* 🖼 Image OCR using EasyOCR
* ✂ Intelligent Document Chunking
* 🧠 Embedding Generation using BAAI/bge-base-en-v1.5
* 🗄 MongoDB Storage
* 🔍 Semantic Search using ChromaDB
* 🤖 AI Responses using Groq Llama 3.3
* 💬 Multi-turn Conversation Memory
* 📚 Source Citation
* 📈 Confidence Score
* 🗂 Document Management APIs

---

# 📚 Why RAG?

Normally, LLMs answer using their training knowledge.

They cannot answer questions about your private industrial documents.

Example:

User uploads:

```
Factory Safety Manual.pdf
```

Question:

```
What is the emergency shutdown procedure?
```

Without RAG:

The model guesses.

With RAG:

The model first retrieves the relevant section from the uploaded document and then answers using only that information.

This makes answers grounded in your documents instead of hallucinating.

---

# 🏗 Project Architecture

```
                User

                  │

                  ▼

          FastAPI Backend

                  │

        ┌─────────┴─────────┐

        ▼                   ▼

   MongoDB Atlas        ChromaDB

(Document Storage)   (Vector Database)

        ▲                   ▲

        │                   │

        └──── Embeddings ───┘

                  ▲

          Sentence Transformer

                  ▲

             Chunking Engine

                  ▲

        PDF / DOCX / Excel / OCR

                  ▲

            Uploaded Documents

                  │

                  ▼

             Groq Llama 3.3

                  │

                  ▼

              Final Answer
```

---

# 🛠 Tech Stack

### Backend

* FastAPI
* Python

### Database

* MongoDB Atlas
* ChromaDB

### AI

* Groq API
* Llama 3.3
* Sentence Transformers
* BAAI/bge-base-en-v1.5

### OCR

* EasyOCR

### Utilities

* LangChain Text Splitters
* Motor
* Pydantic

---

# 📂 Project Structure

```
backend/

│
├── app/
│   ├── api/
│   ├── chunking/
│   ├── db/
│   ├── embeddings/
│   ├── llm/
│   ├── models/
│   ├── ocr/
│   ├── parsers/
│   ├── pipeline/
│   ├── prompts/
│   ├── repositories/
│   ├── retrieval/
│   ├── services/
│   ├── utils/
│   ├── vector/
│   └── main.py
│
├── uploads/
├── chroma_db/
├── requirements.txt
└── .env
```

---

# ⚙ How the System Works

## Step 1 — Upload Document

User uploads:

* PDF
* DOCX
* Excel
* Image

Example:

```
POST /documents/upload
```

The file is stored inside:

```
uploads/
```

---

## Step 2 — Save Metadata

MongoDB stores:

* filename
* path
* extension
* upload date

Example:

```
documents collection
```

---

## Step 3 — Document Parsing

ParserService automatically detects file type.

### PDF

Uses PDF parser.

### DOCX

Uses python-docx.

### Excel

Reads all sheets.

### Image

Uses EasyOCR.

Output:

```
Raw Text
```

---

## Step 4 — Intelligent Chunking

Large documents cannot be embedded directly.

They are split into overlapping chunks.

Example:

```
Document

↓

Chunk 1

↓

Chunk 2

↓

Chunk 3
```

This improves retrieval accuracy.

---

## Step 5 — Embedding Generation

Each chunk is converted into a numerical vector using

```
BAAI/bge-base-en-v1.5
```

Example:

```
"This is a factory manual."

↓

[-0.12, 0.54, ..., 768 values]
```

Every chunk becomes a 768-dimensional vector.

---

## Step 6 — ChromaDB Storage

Each vector is stored along with metadata.

Example metadata:

```
{
    filename,
    document_id,
    chunk_no
}
```

---

## Step 7 — Semantic Search

User asks

```
"What is the generator matrix?"
```

The question is also converted into an embedding.

ChromaDB compares

Question Vector

with

Document Vectors

and returns the most relevant chunks.

---

## Step 8 — Prompt Creation

The system combines

* Conversation History
* Retrieved Chunks
* User Question

into one prompt.

Example:

```
History

Context

Question
```

---

## Step 9 — Groq Llama 3.3

The prompt is sent to Groq.

The LLM generates the final answer using only the retrieved context.

---

## Step 10 — Conversation Memory

Every interaction is stored.

```
User

↓

Assistant

↓

User

↓

Assistant
```

The next question automatically includes previous conversation history.

---

# 🔄 Upload Pipeline

```
Upload

↓

Save File

↓

MongoDB

↓

Parser

↓

Chunking

↓

Embeddings

↓

ChromaDB

↓

Success
```

---

# 💬 Chat Pipeline

```
Question

↓

Conversation History

↓

Semantic Search

↓

Prompt

↓

Groq

↓

Answer

↓

Save Conversation
```

---

# 🧠 Semantic Search

```
Question

↓

Embedding

↓

ChromaDB

↓

Top-K Chunks
```

Only the most relevant chunks are passed to the LLM.

---

# 📦 MongoDB Collections

## documents

Stores uploaded files.

## chunks

Stores all document chunks.

## chat_sessions

Stores chat sessions.

## messages

Stores conversation history.

---

# 📡 API Endpoints

## Health

```
GET /health
```

---

## Upload Document

```
POST /documents/upload
```

---

## List Documents

```
GET /documents
```

---

## Get Document

```
GET /documents/{id}
```

---

## Delete Document

```
DELETE /documents/{id}
```

---

## Semantic Search

```
POST /search
```

Body

```json
{
    "query":"Generator Matrix",
    "top_k":5
}
```

---

## Create Chat Session

```
POST /chat/session
```

Body

```json
{
    "title":"Industrial Chat"
}
```

---

## Ask Question

```
POST /chat/ask
```

Body

```json
{
    "session_id":"...",
    "question":"Who is the faculty?"
}
```

---

# 🚀 Installation

## Clone Repository

```
git clone <repository_url>

cd backend
```

---

## Create Virtual Environment

Windows

```
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```
pip install -r requirements.txt
```

---

## Create .env

Example:

```
MONGODB_URI=your_mongodb_connection_string

GROQ_API_KEY=your_groq_api_key
```

---

## Run Server

```
python run.py  
```

Backend runs on

```
http://127.0.0.1:8000
```

## Run frontend
streamlit run app.py




---

# 🧪 Testing

The project was tested using Postman.

Verified modules:

* Health API
* Document Upload
* PDF Parsing
* DOCX Parsing
* Excel Parsing
* OCR
* Chunking
* Embedding Generation
* ChromaDB Storage
* Semantic Search
* Conversation Memory
* Chat Sessions
* RAG Response
* Source Citation
* Confidence Score
* Document Management

---

# 📈 Future Improvements

* Hybrid Search (Keyword + Vector Search)
* Streaming Responses
* Authentication & Authorization
* Role-Based Access Control
* Document Summarization
* Multi-language Support
* Feedback-based Answer Ranking
* Reranking Models
* Docker Deployment
* Kubernetes Deployment

---

# 👨‍💻 Author

Developed as an Industrial AI Assistant backend using:

* FastAPI
* MongoDB Atlas
* ChromaDB
* Groq Llama 3.3
* EasyOCR
* Sentence Transformers
* LangChain Text Splitters

This project demonstrates a complete Retrieval-Augmented Generation (RAG) pipeline for industrial document question answering with conversational memory.
