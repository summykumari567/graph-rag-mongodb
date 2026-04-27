# 🚀 Graph-Aware RAG with MongoDB

## 📌 Overview

This project demonstrates how to build a **Graph-Aware Retrieval-Augmented Generation (RAG)** system using MongoDB.

Instead of relying only on vector similarity, we:

* Perform **semantic (vector) search**
* Expand results using **graph relationships (`related_ids`)**
* Retrieve **context-rich documents**

👉 This improves answer quality by including structurally related knowledge.

---

## 🧠 How It Works

1. **Semantic Search**

   * Find top-k relevant documents

2. **Graph Expansion**

   * Traverse `related_ids` (like a graph)
   * Expand for `n` hops

3. **Aggregation**

   * Combine all visited documents
   * Remove duplicates

---

## 📂 Project Structure

```
graph-rag-mongodb/
│── main.py        # Entry point
│── db.py          # MongoDB connection
│── rag.py         # Graph RAG logic
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash
python main.py
```

---

## 🧩 Example MongoDB Document

```json
{
  "_id": 1,
  "text": "MongoDB basics",
  "related_ids": [2, 3]
}
```

---

## 🧪 Core Logic (Graph RAG)

```python
def graph_rag_retrieve(query, col, hops=2, top_k=5):
    seed_docs = semantic_search(query, col, top_k)
    seed_ids = [r["_id"] for r in seed_docs]

    visited = set(seed_ids)
    frontier = list(seed_ids)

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

    return list(col.find({"_id": {"$in": list(visited)}}))
```

---

## 🔥 Real Use Case

### Query:

```
"Explain LLM fine-tuning"
```

### Traditional RAG:

* Returns only directly similar docs

### Graph RAG:

* Adds related concepts like:

  * embeddings
  * transformers
  * datasets

👉 Result: **Better, more complete answers**

---

## 🛠️ Tech Stack

* Python
* MongoDB
* PyMongo

---

## 🚀 Future Improvements

* MongoDB Atlas Vector Search
* FAISS / Pinecone integration
* LangChain / LlamaIndex pipelines
* Ranking using PageRank-like scoring

---

## 💡 Key Idea

> Combine **vector similarity + graph relationships**
> to build **context-aware intelligent retrieval systems**

---

## 📜 License

MIT License
