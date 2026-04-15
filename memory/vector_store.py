import json
import os
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

DATA_FILE = "memory_store.json"

documents = []
vectors = []


def load_memory():

    global documents, vectors

    if os.path.exists(DATA_FILE):

        with open(DATA_FILE, "r") as f:
            data = json.load(f)

        documents = data["documents"]

        vectors = [
            np.array(v)
            for v in data["vectors"]
        ]


def save_memory():

    data = {
        "documents": documents,
        "vectors": [
            v.tolist()
            for v in vectors
        ]
    }

    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


def add_fact(text):

    embedding = model.encode(text)

    documents.append(text)

    vectors.append(embedding)

    save_memory()


def search_fact(query):

    if not vectors:
        return None

    query_vector = model.encode(query)

    similarities = []

    for v in vectors:

        sim = np.dot(query_vector, v) / (
            np.linalg.norm(query_vector)
            * np.linalg.norm(v)
        )

        similarities.append(sim)

    best_index = np.argmax(similarities)

    return documents[best_index]


load_memory()