import faiss
import pickle
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

INDEX_PATH = "rag_store/index.faiss"
META_PATH = "rag_store/meta.pkl"

class RAGQueryAgent:
    def __init__(self, k=4):
        self.k = k
        self.index = faiss.read_index(INDEX_PATH)

        with open(META_PATH, "rb") as f:
            store = pickle.load(f)

        self.texts = store["texts"]
        self.meta = store["meta"]

    def embed_query(self, query):
        resp = client.embeddings.create(
            model="text-embedding-3-small",
            input=[query]
        )
        return np.array(resp.data[0].embedding, dtype="float32").reshape(1, -1)

    def run(self, question):
        q_emb = self.embed_query(question)
        _, idxs = self.index.search(q_emb, self.k)

        context = "\n\n".join(self.texts[i] for i in idxs[0])

        prompt = f"""
You are a scientific assistant.
Answer ONLY using the context below.
If the answer is not in the context, say "Not found in documents."

Context:
{context}

Question:
{question}
"""

        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            messages=[{"role": "user", "content": prompt}]
        )

        return resp.choices[0].message.content
