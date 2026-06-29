# 🎨 IndusMind Frontend (Streamlit)

## 📌 Overview

This is the **Streamlit frontend** for the **IndusMind – Industrial AI Assistant**.

The frontend provides a simple graphical interface to interact with the FastAPI backend during development and testing. It allows users to upload documents, create chat sessions, perform semantic search, and ask questions about uploaded documents without using Postman.

> **Note:** This Streamlit application is intended for development and backend testing. A production-ready UI can later be built using React or Next.js without changing the backend APIs.

---

# ✨ Features

* 📂 Upload PDF, DOCX, Excel, and Image files
* 📄 View uploaded documents
* ❌ Delete uploaded documents
* 💬 Create chat sessions
* 🤖 Ask questions about uploaded documents
* 🔍 Perform semantic search
* 📚 View document sources
* 📈 Display confidence score
* 🔄 Simple interface for testing backend APIs

---

# 🏗 Architecture

```text
                User
                  │
                  ▼
        Streamlit Frontend
                  │
        HTTP REST API Calls
                  │
                  ▼
          FastAPI Backend
                  │
        MongoDB + ChromaDB
                  │
                  ▼
          Groq Llama 3.3
```

The frontend itself does not perform AI processing. It simply sends requests to the backend and displays the returned results.

---

# 📂 Project Structure

```text
frontend/
│
├── app.py
├── requirements.txt
├── README.md
└── venv/        (optional)
```

---

# ⚙ Requirements

* Python 3.10+
* Streamlit
* Requests
* Running FastAPI backend

---

# 📦 Installation

## Clone the Repository

```bash
git clone <repository_url>

cd frontend
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

Example `requirements.txt`

```text
streamlit
requests
```

---

# ▶ Running the Application

Before starting the frontend, ensure the FastAPI backend is already running.

Backend:

```bash
uvicorn app.main:app --reload
```

Then start Streamlit:

```bash
streamlit run app.py
```

The application will open automatically in your browser.

Default URL:

```text
http://localhost:8501
```

---

# 🔗 Backend Connection

The frontend communicates with the FastAPI backend using REST APIs.

Example:

```python
BASE_URL = "http://127.0.0.1:8000"
```

If your backend runs on another server, update the `BASE_URL` accordingly.

---

# 🚀 Workflow

## 1. Create Chat Session

Enter a session title and create a new conversation.

↓

Backend returns:

* Session ID

---

## 2. Upload Document

Supported formats:

* PDF
* DOCX
* XLSX
* XLS
* PNG
* JPG
* JPEG

↓

Backend automatically performs:

* Parsing
* OCR (for images)
* Chunking
* Embedding generation
* ChromaDB indexing

---

## 3. Ask Questions

Enter a natural language question such as:

* Who is the faculty?
* What is the course name?
* What are the judging criteria?
* Explain Question 5.

↓

Backend performs Retrieval-Augmented Generation (RAG) and returns:

* AI-generated answer
* Source document(s)
* Confidence score

---

## 4. Semantic Search

Search directly within uploaded documents without generating an AI answer.

Useful for inspecting retrieved chunks during testing.

---

# 📡 Backend APIs Used

| Feature         | API                      |
| --------------- | ------------------------ |
| Create Session  | `POST /chat/session`     |
| Upload Document | `POST /documents/upload` |
| List Documents  | `GET /documents`         |
| Delete Document | `DELETE /documents/{id}` |
| Semantic Search | `POST /search`           |
| Ask Question    | `POST /chat/ask`         |

---

# 💬 Example Chat

**User**

```text
Who is the faculty?
```

**Assistant**

```text
Dr. Chandradeep Singh
```

Source:

```text
END SEM Information Theory 2023.pdf
```

Confidence:

```text
68.42%
```

---

# 📄 Supported Document Types

| Type                 | Supported |
| -------------------- | --------- |
| PDF                  | ✅         |
| DOCX                 | ✅         |
| Excel                | ✅         |
| Image (PNG/JPG/JPEG) | ✅         |

---

# 🧪 Purpose

This frontend is primarily designed for:

* Backend testing
* API validation
* Retrieval verification
* OCR testing
* Chat testing
* Demonstrating the RAG workflow

It is intentionally lightweight to make backend debugging simple.

---

# 📈 Future Enhancements

Possible improvements include:

* Modern React/Next.js frontend
* User authentication
* Chat history sidebar
* Streaming AI responses
* Dark mode
* File upload progress bar
* Multiple chat conversations
* Rich markdown rendering
* Source highlighting
* Mobile responsive interface

---

# 👨‍💻 Developer Notes

This frontend serves as a development interface for the IndusMind backend. It communicates entirely through REST APIs, making it easy to replace with any frontend framework in the future without modifying backend logic.

The backend remains the core of the application, while the frontend acts as a client for document management, semantic search, and conversational AI.
