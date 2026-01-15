import faiss
from sentence_transformers import SentenceTransformer

# Initialize embedding model and FAISS
embed_model = SentenceTransformer('all-MiniLM-L6-v2')
dimension = 384
index = faiss.IndexFlatL2(dimension)
documents = []

def add_vectors(chunks):
    embeddings = embed_model.encode(chunks)
    index.add(embeddings)
    documents.extend(chunks)

def search_vectors(query_embedding, top_k=3):
    if len(documents) == 0:
        return []

    k = min(top_k, len(documents))
    distances, indices = index.search(query_embedding, k)
    results = [documents[i] for i in indices[0] if i < len(documents)]
    return results

def get_context_for_question(question, top_k=3):
    q_embedding = embed_model.encode([question])
    return search_vectors(q_embedding, top_k)

def has_documents():
    return len(documents) > 0

def chunk_text(text, size=500):
    return [text[i:i+size] for i in range(0, len(text), size)]
