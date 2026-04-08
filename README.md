# 🧠 Privacy-Focused Local AI Assistant

A **fully offline, privacy-first AI assistant** built using Flask, Hugging Face Transformers, FAISS, and MongoDB.
This system allows users to upload documents, ask questions, and receive accurate answers using a **Retrieval-Augmented Generation (RAG)** pipeline — all running locally with **zero external API calls**.

---

# 🚀 Features

* 📄 Upload PDF and TXT documents
* 🤖 Ask questions about your documents
* 🧠 RAG-based intelligent answers (context-aware)
* 🔍 Semantic search using FAISS
* 💬 Chat history stored locally (MongoDB)
* 📂 Document management (view/delete files)
* 🔒 100% offline & privacy-focused (no cloud APIs)
* ⚡ Optimized for local performance
* 🎨 Clean chat UI (HTML, CSS, JS)

---

# 🏗️ Tech Stack

### Backend

* Python (Flask)
* Hugging Face Transformers (Local LLM: TinyLlama)
* Sentence Transformers (Embeddings)
* FAISS (Vector Database)
* MongoDB (Local database)

### Frontend

* HTML
* CSS
* JavaScript (Vanilla)

### Tools

* VS Code
* Thunder Client / Postman (API testing)

---

# 🧠 System Architecture

User Query → Embed Question → FAISS Search → Retrieve Chunks → LLM (TinyLlama) → Answer

### RAG Pipeline:

1. Upload document
2. Extract text (PDF/TXT)
3. Split into chunks
4. Generate embeddings
5. Store in FAISS
6. Query → retrieve relevant chunks
7. Pass context to LLM
8. Generate final answer

---

# 📁 Project Structure

```
local-ai-assistant/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   │   └── main_routes.py
│   │   ├── services/
│   │   │   ├── llm_service.py
│   │   │   ├── embedding_service.py
│   │   │   ├── vector_store.py
│   │   │   └── text_extractor.py
│   │   ├── utils/
│   │   │   ├── text_utils.py
│   │   │   └── file_utils.py
│   │   └── __init__.py
│   └── run.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── uploads/
├── vectorstore/
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```
git clone https://github.com/your-username/local-ai-assistant.git
cd local-ai-assistant
```

---

## 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   (Windows)
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 4️⃣ Start MongoDB (Local)

Make sure MongoDB is running locally:

```
mongod
```

---

## 5️⃣ Run Backend

```
python backend/run.py
```

Server will start at:

```
http://127.0.0.1:5000
```

---

## 6️⃣ Open Frontend

Open `frontend/index.html` in your browser.

---

# 📡 API Endpoints

## 🔹 Upload Document

```
POST /upload
Form-data: file
```

---

## 🔹 Ask Question

```
POST /query
Body:
{
  "question": "What is AI?"
}
```

---

## 🔹 Get Chat History

```
GET /history
```

---

## 🔹 Get Documents

```
GET /documents
```

---

## 🔹 Delete Document

```
DELETE /delete/<filename>
```

---

# ⚡ Performance Optimizations

* Limit context to top 3 chunks
* Low temperature (0.1) for stable answers
* FAISS for fast similarity search
* Efficient chunking strategy
* Lightweight local LLM (TinyLlama)

---

# 🔒 Privacy

* ❌ No external API calls
* ❌ No cloud storage
* ✅ All data stored locally
* ✅ Full control over documents

---

# 🧪 Testing

Use:

* Thunder Client (VS Code)
* Postman

Test endpoints:

* `/upload`
* `/query`
* `/history`

---

# 🐳 Docker (Optional)

## Build Image

```
docker build -t local-ai-assistant .
```

## Run Container

```
docker run -p 5000:5000 local-ai-assistant
```

---

# 🧠 Future Improvements

* 🔐 User Authentication (JWT / OAuth)
* 🎙 Voice Assistant Integration
* ⚡ Streaming Responses (like ChatGPT)
* 📊 Reranking for better accuracy
* 📱 Mobile/Desktop App
* 🧠 Multi-user support

---

# 💼 Use Cases

* Personal knowledge assistant
* Offline research tool
* Secure enterprise document Q&A
* Student study assistant

---

# 🙌 Acknowledgements

* Hugging Face Transformers
* FAISS by Facebook AI
* MongoDB

---

# 📜 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this useful:

* Star ⭐ the repo
* Share with others
* Contribute improvements

---

# 🚀 Author

**Sanjit Kumar**

---

🔥 Built with focus on **privacy, performance, and real-world usability**
