# memory/vector_store.py

import json
import numpy as np
import time

from memory.embedder import get_embeddings_client, embed_text

DB_FILE = "vector_memory.json"

# anti-spam embeddings
LAST_CALL = 0
MIN_DELAY = 1.5  # secondes


# =====================================================
# DB
# =====================================================

def load_db():
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_db(db):
    try:
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(db, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"⚠️ Erreur save DB : {e}")


# =====================================================
# SIMILARITÉ
# =====================================================

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)

    denom = (np.linalg.norm(a) * np.linalg.norm(b))
    if denom == 0:
        return 0.0

    return float(np.dot(a, b) / denom)


# =====================================================
# ADD MEMORY (SAFE 🔥)
# =====================================================

def add_memory(text: str):
    global LAST_CALL

    # ❌ filtre inutile
    if not text or len(text) < 10:
        return

    # ❌ anti spam API
    if time.time() - LAST_CALL < MIN_DELAY:
        return

    LAST_CALL = time.time()

    try:
        client = get_embeddings_client()
        vector = embed_text(client, text)

        db = load_db()

        db.append({
            "text": text,
            "vector": vector
        })

        save_db(db)

        print("🧠 Mémoire ajoutée")

    except Exception as e:
        print(f"⚠️ Mémoire ignorée (API KO) : {e}")


# =====================================================
# SEARCH MEMORY (SAFE 🔥)
# =====================================================

def search_memory(query: str, top_k: int = 3):

    if not query:
        return []

    try:
        client = get_embeddings_client()
        query_vec = embed_text(client, query)
    except Exception as e:
        print(f"⚠️ Recherche mémoire impossible : {e}")
        return []

    db = load_db()

    if not db:
        return []

    scored = []

    for item in db:
        try:
            score = cosine_similarity(query_vec, item["vector"])
            scored.append((score, item["text"]))
        except:
            continue

    scored.sort(reverse=True, key=lambda x: x[0])

    return [text for _, text in scored[:top_k]]