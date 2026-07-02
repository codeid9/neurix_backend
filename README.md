# 🧠 Neurix Backend

FastAPI backend powering the Neurix AI RAG application.

## ✨ Features

- FastAPI
- JWT Authentication
- File Upload
- PDF Parsing
- Embeddings
- ChromaDB Vector Database
- Gemini Integration
- Retrieval-Augmented Generation (RAG)

---

## 🛠 Tech Stack

- Python
- FastAPI
- SQLAlchemy
- Alembic
- Pydantic
- PyMuPDF
- ChromaDB
- LangChain
- Google Gemini

---

## 📂 Folder Structure

```
app/
│
├── api/
├── core/
├── db/
├── models/
├── schemas/
├── services/
├── utils/
└── main.py
```

---

## 🚀 Getting Started

Create virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run server

```bash
uvicorn app.main:app --reload
```

Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## 📌 Roadmap

- [x] FastAPI Setup
- [ ] Environment Configuration
- [ ] JWT Authentication
- [ ] SQLite Database
- [ ] File Upload
- [ ] PDF Parsing
- [ ] Chunking
- [ ] Embeddings
- [ ] ChromaDB
- [ ] Gemini Integration
- [ ] Chat History
- [ ] Deployment

---

## 📄 License

MIT