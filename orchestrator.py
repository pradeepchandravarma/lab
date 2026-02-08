import os
from azure_secrets import get_secret

# ---- Load secrets into env (ONCE) ----
os.environ["OPENAI_API_KEY"] = get_secret("OPENAI-API-KEY")
os.environ["COSMOS_DB_ENDPOINT"] = get_secret("COSMOS-DB-ENDPOINT")
os.environ["COSMOS_DB_KEY"] = get_secret("COSMOS-DB-KEY")
os.environ["AZURE_SEARCH_KEY"] = get_secret("AZURE-SEARCH-KEY")
os.environ["AZURE_SEARCH_ENDPOINT"] = get_secret("AZURE-SEARCH-ENDPOINT")
from agents.ingestion_agent import IngestionAgent
from agents.validation_agent import ValidationAgent
from agents.persistence_agent import PersistenceAgent
from agents.retrieval_agent import RetrievalAgent
from agents.visualization_agent import VisualizationAgent
from schemas import RetrievalQuery
from rag.query_agent import RAGQueryAgent

from azure.cosmos import CosmosClient
import os


class Orchestrator:
    def __init__(self):
        # ---- Cosmos DB connection ----
        cosmos_endpoint = os.environ["COSMOS_DB_ENDPOINT"]
        cosmos_key = os.environ["COSMOS_DB_KEY"]

        client = CosmosClient(cosmos_endpoint, cosmos_key)
        db = client.get_database_client("lab")
        container = db.get_container_client("experiments")

        # ---- write pipeline ----
        self.ingestion = IngestionAgent()
        self.validation = ValidationAgent()
        self.persistence = PersistenceAgent(container)

        # ---- read / plot pipeline ----
        self.retrieval = RetrievalAgent(container)
        self.visualization = VisualizationAgent()

        # ---- RAG pipeline ----
        self.rag = RAGQueryAgent()

    # ---------- INSERT ----------
    def run_insert(self, user_input: str):
        payload = self.ingestion.run(user_input)
        payload = self.validation.run(payload)
        self.persistence.run(payload)
        return payload

    # ---------- PLOT ----------
    def run_plot_all(self):
        rows = self.retrieval.run(RetrievalQuery())
        fig = self.visualization.plot_xy(rows)
        return fig, rows

    # ---------- RAG ----------
    def run_rag(self, question: str) -> str:
        return self.rag.run(question)
