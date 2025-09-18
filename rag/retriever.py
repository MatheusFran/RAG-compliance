import chromadb
from sentence_transformers import SentenceTransformer

chroma_client = chromadb.Client()

def retriever_rag(query, collection_name="compliance", top_k=3):
    collection = chroma_client.get_collection(name=collection_name)
    model = SentenceTransformer("all-MiniLM-L6-v2")
    query_emb = model.encode([query]).tolist()
    results = collection.query(
        query_embeddings=query_emb,
        n_results=top_k
    )
    return results
