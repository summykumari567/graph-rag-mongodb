def graph_rag_retrieve(query, col, hops=2, top_k=5):
    # Step 1: semantic search (vector search)
    seed_docs = semantic_search(query, col, top_k)
    seed_ids = [r["_id"] for r in seed_docs]

    visited = set(seed_ids)
    frontier = list(seed_ids)

    # Step 2: graph expansion
    for _ in range(hops):
        neighbors = col.find(
            {"_id": {"$in": frontier}},
            {"related_ids": 1}
        )

        new_ids = [
            rid for doc in neighbors
            for rid in doc.get("related_ids", [])
            if rid not in visited
        ]

        visited.update(new_ids)
        frontier = new_ids

    # Step 3: fetch all relevant docs
    results = list(col.find({"_id": {"$in": list(visited)}}))
    return results