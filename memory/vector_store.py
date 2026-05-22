# memory/vector_store.py

import json
import numpy as np
from memory.embedder import get_embeddings_client, embed_text


DB_FILE = "vector_memory.json"


def load_db():
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_db(db):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)

    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


# =====================================================
# ADD MEMORY
# =====================================================

def add_memory(text: str):
    client = get_embeddings_client()
    vector = embed_text(client, text)

    db = load_db()

    db.append({
        "text": text,
        "vector": vector
    })

    save_db(db)


# =====================================================
# SEARCH MEMORY
# =====================================================

def search_memory(query: str, top_k: int = 3):
    client = get_embeddings_client()
    query_vec = embed_text(client, query)

    db = load_db()

    scored = []

    for item in db:
        score = cosine_similarity(query_vec, item["vector"])
        scored.append((score, item["text"]))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [text for _, text in scored[:top_k]]