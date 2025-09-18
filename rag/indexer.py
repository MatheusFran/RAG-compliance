from sentence_transformers import SentenceTransformer
import chromadb

chroma_client = chromadb.Client()


def indexer_rag(files):
    collection = chroma_client.create_collection(name="compliance")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(files)

    ids = [f"doc_{i}" for i in range(len(files))]

    collection.add(
        ids=ids,
        documents=files,
        embeddings=embeddings
    )

    return collection