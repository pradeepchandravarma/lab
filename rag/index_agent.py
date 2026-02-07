import os
import pickle
import faiss
import numpy as np
from openai import OpenAI
from rag.chunker import load_and_chunk_pdf
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

VECTOR_DIR = "rag_store"
INDEX_PATH = os.path.join(VECTOR_DIR, "index.faiss")
META_PATH = os.path.join(VECTOR_DIR, "meta.pkl")

EMBEDDING_DIM = 1536  # text-embedding-3-small

class RAGIndexAgent:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(VECTOR_DIR, exist_ok=True)

    def embed(self, texts):
        resp = client.embeddings.create(
            model="text-embedding-3-small",
            input=texts
        )
        return np.array([r.embedding for r in resp.data], dtype="float32")

    def build_index(self):
        all_chunks = []
        metadata = []

        for file in os.listdir(self.data_dir):
            if not file.endswith(".pdf"):
                continue

            path = os.path.join(self.data_dir, file)
            chunks = load_and_chunk_pdf(path)

            for chunk in chunks:
                all_chunks.append(chunk)
                metadata.append({"source": file})

        embeddings = self.embed(all_chunks)

        index = faiss.IndexFlatL2(EMBEDDING_DIM)
        index.add(embeddings)

        faiss.write_index(index, INDEX_PATH)
        with open(META_PATH, "wb") as f:
            pickle.dump({"texts": all_chunks, "meta": metadata}, f)

        print(f"✅ Indexed {len(all_chunks)} chunks from PDFs")
