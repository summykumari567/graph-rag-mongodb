from db import get_collection
from rag import graph_rag_retrieve

def semantic_search(query, col, top_k):
    # Dummy example (replace with vector DB or Atlas Search)
    return list(col.find().limit(top_k))

if __name__ == "__main__":
    col = get_collection()
    query = "What is MongoDB graph RAG?"

    results = graph_rag_retrieve(query, col)

    for r in results:
        print(r)