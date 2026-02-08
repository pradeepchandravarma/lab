from openai import OpenAI
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
import os

# ---- Read from environment (already loaded by orchestrator) ----
AZURE_SEARCH_ENDPOINT = os.environ["AZURE_SEARCH_ENDPOINT"]
AZURE_SEARCH_KEY = os.environ["AZURE_SEARCH_KEY"]
AZURE_SEARCH_INDEX = "nanopore-doc-index"

client = OpenAI()

search_client = SearchClient(
    endpoint=AZURE_SEARCH_ENDPOINT,
    index_name=AZURE_SEARCH_INDEX,
    credential=AzureKeyCredential(AZURE_SEARCH_KEY),
)

class RAGQueryAgent:
    def __init__(self, k: int = 5):
        self.k = k

    def run(self, question: str) -> str:
        # 1️⃣ Retrieve from Azure AI Search (HYBRID)
        results = search_client.search(
            search_text=question,
            top=self.k
        )

        chunks = [r["content"] for r in results if "content" in r]

        if not chunks:
            return "Not found in documents."

        context = "\n\n".join(chunks)

        # 2️⃣ Grounded prompt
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
