import os
import json
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

# Paths relative to app/ folder
BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data")
FAISS_INDEX_PATH = os.path.join(DATA_DIR, "faiss.index")
MEMORY_STORE_PATH = os.path.join(DATA_DIR, "memory_store.json")

os.makedirs(DATA_DIR, exist_ok=True)

model = SentenceTransformer('all-MiniLM-L6-v2')
dimension = 384

# Load persistent index from disk if exists
if os.path.exists(FAISS_INDEX_PATH):
    index = faiss.read_index(FAISS_INDEX_PATH)
else:
    index = faiss.IndexFlatL2(dimension)

if os.path.exists(MEMORY_STORE_PATH):
    with open(MEMORY_STORE_PATH, "r") as f:
        memory_store = json.load(f)
else:
    memory_store = []


def embed_text(text: str) -> np.ndarray:
    return model.encode([text])[0]


def _persist():
    faiss.write_index(index, FAISS_INDEX_PATH)
    with open(MEMORY_STORE_PATH, "w") as f:
        json.dump(memory_store, f, indent=2)


def add_to_memory(text: str, metadata: dict):
    vector = embed_text(text)
    index.add(np.array([vector]).astype("float32"))
    memory_store.append({"text": text, "metadata": metadata})
    _persist()


def retrieve_memory(query: str, top_k: int = 3) -> list:
    if index.ntotal == 0:
        return []
    query_vector = embed_text(query)
    D, I = index.search(np.array([query_vector]).astype("float32"), top_k)
    return [memory_store[idx] for idx in I[0] if idx < len(memory_store)]
