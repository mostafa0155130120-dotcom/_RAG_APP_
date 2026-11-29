import chromadb
from pathlib import Path
from Modules.embedding import load_model


DB_PATH = Path(__file__).resolve().parent.parent / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))
embedding_model = load_model()


def get_collection():
    return client.get_or_create_collection(name="Course")


def build_vectordb(chunks):
    if not chunks:
        raise ValueError("No chunks provided.")

    collection = get_collection()

    existing_ids = collection.get()["ids"]

    if existing_ids:
        collection.delete(ids=existing_ids)

    embeddings = embedding_model.encode(chunks)

    ids = [str(i) for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings.tolist(),
        ids=ids
    )

    return collection


def retrieve(question, collection):
    if collection.count() == 0:
        return ""

    query_embedding = embedding_model.encode([question])

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=min(3, collection.count())
    )

    documents = results["documents"][0]

    return "\n\n".join(documents)
