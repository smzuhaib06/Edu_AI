import os, json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STORE_FILE = os.path.join("data", "vector_store.json")

class LocalVectorStore:
    def __init__(self):
        self.data = []
        self.load()

    def add(self, text, metadata):
        self.data.append({"text": text, "metadata": metadata})
        self.save()

    def query(self, query, top_k=3):
        if not self.data:
            return []
        docs = [d["text"] for d in self.data]
        vectorizer = TfidfVectorizer()
        tfidf = vectorizer.fit_transform(docs + [query])
        sims = cosine_similarity(tfidf[-1], tfidf[:-1]).flatten()
        ranked = sorted(
            [{"score": float(sims[i]), "metadata": self.data[i]["metadata"]}
             for i in range(len(sims))],
            key=lambda x: x["score"], reverse=True
        )
        return ranked[:top_k]

    def save(self):
        os.makedirs("data", exist_ok=True)
        with open(STORE_FILE, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def load(self):
        if os.path.exists(STORE_FILE):
            with open(STORE_FILE, "r", encoding="utf-8") as f:
                self.data = json.load(f)
