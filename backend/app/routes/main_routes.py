from flask import Blueprint, jsonify, request, current_app
from werkzeug.utils import secure_filename
import os
from app import db
from datetime import datetime

# Utils
from app.utils.file_utils import allowed_file
from app.services.text_extractor import extract_text_from_pdf, extract_text_from_txt
from app.utils.text_utils import chunk_text

# Embeddings + Vector DB
from app.services.embedding_service import generate_embeddings, model
from app.services.vector_store import (
    create_faiss_index,
    save_index,
    load_index,
    search_similar
)

# LLM
from app.services.llm_service import generate_answer

import numpy as np

main_bp = Blueprint("main", __name__)


# ==============================
# ✅ HOME ROUTE
# ==============================
@main_bp.route("/", methods=["GET"])
def home():
    return jsonify({"message": "🚀 Local AI Assistant Backend Running"})


# ==============================
# 📤 FILE UPLOAD + AI PROCESSING
# ==============================
@main_bp.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename, current_app.config["ALLOWED_EXTENSIONS"]):
        filename = secure_filename(file.filename)

        upload_folder = current_app.config["UPLOAD_FOLDER"]
        os.makedirs(upload_folder, exist_ok=True)

        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)

        try:
            # ==============================
            # TEXT EXTRACTION
            # ==============================
            if filename.lower().endswith(".pdf"):
                text = extract_text_from_pdf(file_path)
            elif filename.lower().endswith(".txt"):
                text = extract_text_from_txt(file_path)
            else:
                return jsonify({"error": "Unsupported file"}), 400

            # ==============================
            # TEXT CHUNKING
            # ==============================
            chunks = chunk_text(text)
            print(f"✅ Extracted {len(chunks)} chunks")

            # ==============================
            # EMBEDDINGS
            # ==============================
            embeddings = generate_embeddings(chunks)
            print("✅ Embeddings generated")

            # ==============================
            # FAISS INDEX
            # ==============================
            index, metadata = load_index()

            new_metadata = [{"text": chunk, "filename": filename} for chunk in chunks]

            if index is None:
                index = create_faiss_index(embeddings)
                metadata = new_metadata
                print("🆕 Created new FAISS index")
            else:
                index.add(np.array(embeddings))
                metadata.extend(new_metadata)
                print("➕ Updated existing FAISS index")

            save_index(index, metadata)
            print("💾 FAISS index saved")

        except Exception as e:
            return jsonify({
                "error": "Processing failed",
                "details": str(e)
            }), 500

        # ==============================
        # SAVE FILE INFO
        # ==============================
        db.files.insert_one({
            "filename": filename,
            "path": file_path,
            "chunks": chunks,
            "uploaded_at": datetime.utcnow()
        })

        return jsonify({
            "message": "File uploaded & AI processed successfully",
            "filename": filename,
            "chunks": len(chunks)
        })

    return jsonify({"error": "Invalid file type"}), 400


# ==============================
# 🤖 QUERY (RAG)
# ==============================
@main_bp.route("/query", methods=["POST"])
def query():

    # ✅ SAFE JSON VALIDATION
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({"error": "Question is required"}), 400

    question = data["question"].strip()

    if question == "":
        return jsonify({"error": "Empty question"}), 400

    # ==============================
    # LOAD INDEX
    # ==============================
    index, metadata = load_index()

    if index is None or metadata is None:
        return jsonify({"error": "No documents uploaded yet"}), 400

    try:
        # ==============================
        # EMBEDDING
        # ==============================
        query_embedding = model.encode([question])[0]

        # ==============================
        # RETRIEVAL
        # ==============================
        relevant_chunks = search_similar(query_embedding, index, metadata)

        if not relevant_chunks:
            return jsonify({"error": "No relevant context found"}), 400

        # ==============================
        # 🔥 OPTIMIZED CONTEXT (TOP 3)
        # ==============================
        context = "\n".join([
            chunk["text"] if isinstance(chunk, dict) else chunk
            for chunk in relevant_chunks[:3]
        ])

        # ==============================
        # GENERATE ANSWER
        # ==============================
        answer = generate_answer(context, question)

        # ==============================
        # SOURCE TRACKING
        # ==============================
        sources = list(set([
            chunk["filename"] for chunk in relevant_chunks
            if isinstance(chunk, dict) and "filename" in chunk
        ]))

        # ==============================
        # SAVE CHAT
        # ==============================
        db.chats.insert_one({
            "question": question,
            "answer": answer,
            "sources": sources,
            "created_at": datetime.utcnow()
        })

        return jsonify({
            "question": question,
            "answer": answer,
            "sources": sources
        })

    except Exception as e:
        return jsonify({
            "error": "Query failed",
            "details": str(e)
        }), 500


# ==============================
# 📜 CHAT HISTORY
# ==============================
@main_bp.route("/history", methods=["GET"])
def get_history():
    chats = list(db.chats.find({}, {"_id": 0}).sort("created_at", -1))
    return jsonify(chats)


# ==============================
# 📂 GET DOCUMENTS
# ==============================
@main_bp.route("/documents", methods=["GET"])
def get_documents():
    docs = list(db.files.find({}, {"_id": 0}).sort("uploaded_at", -1))
    return jsonify(docs)


# ==============================
# 🗑️ DELETE DOCUMENT
# ==============================
@main_bp.route("/delete/<filename>", methods=["DELETE"])
def delete_document(filename):

    doc = db.files.find_one({"filename": filename})

    if not doc:
        return jsonify({"error": "File not found"}), 404

    if os.path.exists(doc["path"]):
        os.remove(doc["path"])

    db.files.delete_one({"filename": filename})

    return jsonify({"message": "File deleted successfully"})