import faiss
import numpy as np
import os
import pickle

# ==============================
# 📁 FILE PATHS
# ==============================
VECTOR_PATH = "backend/vectorstore/faiss_index.bin"
META_PATH = "backend/vectorstore/metadata.pkl"


# ==============================
# ✅ CREATE FAISS INDEX
# ==============================
def create_faiss_index(embeddings):
    dim = len(embeddings[0])  # dimension of embedding
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))
    return index


# ==============================
# ✅ SAVE INDEX + METADATA
# ==============================
def save_index(index, metadata):
    os.makedirs("backend/vectorstore", exist_ok=True)

    # Save FAISS index
    faiss.write_index(index, VECTOR_PATH)

    # Save metadata (chunks)
    with open(META_PATH, "wb") as f:
        pickle.dump(metadata, f)


# ==============================
# ✅ LOAD INDEX + METADATA
# ==============================
def load_index():
    if not os.path.exists(VECTOR_PATH):
        return None, None

    index = faiss.read_index(VECTOR_PATH)

    with open(META_PATH, "rb") as f:
        metadata = pickle.load(f)

    return index, metadata


# ==============================
# 🔍 SEARCH SIMILAR CHUNKS
# ==============================
def search_similar(query_embedding, index, metadata, top_k=3):
    """
    query_embedding: single embedding vector
    index: FAISS index
    metadata: list of text chunks
    top_k: number of results
    """

    # Convert to numpy array
    query_embedding = np.array([query_embedding])

    # Perform search
    distances, indices = index.search(query_embedding, top_k)

    # ✅ FIXED HERE (indices instead of I)
    results = [metadata[i] for i in indices[0]]

    return results