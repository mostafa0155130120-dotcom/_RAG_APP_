from functools import lru_cache
from sentence_transformers import SentenceTransformer


@lru_cache(maxsize=1)
def load_model():
    print("Loading embedding model...")
    return SentenceTransformer("all-MiniLM-L6-v2")
