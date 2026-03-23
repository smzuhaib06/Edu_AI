# init_seed.py
from vector_store import LocalVectorStore
import json, os

store = LocalVectorStore()
seed_file = "data/seed_qas_ta.json"

if not os.path.exists(seed_file):
    print("Place seed_qas_ta.json into data/")
else:
    with open(seed_file, "r", encoding="utf-8") as f:
        qas = json.load(f)
    for qa in qas:
        combined = qa["question"] + " ANSWER: " + qa["answer"]
        meta = {"time":"seed", "question": qa["question"], "answer": qa["answer"], "lang": qa.get("lang","ta")}
        store.add(combined, meta)
    print("Seeded local vector store with", len(qas), "items.")
