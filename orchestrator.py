import mysql.connector

from agents.ingestion_agent import IngestionAgent
from agents.validation_agent import ValidationAgent
from agents.persistence_agent import PersistenceAgent
from agents.retrieval_agent import RetrievalAgent
from agents.visualization_agent import VisualizationAgent
from agents.chat_agent import ChatAgent
from schemas import RetrievalQuery

from rag.query_agent import RAGQueryAgent


class Orchestrator:
    def __init__(self, mysql_cfg: dict):
        # ---- database connection ----
        self.conn = mysql.connector.connect(**mysql_cfg)

        # ---- write pipeline ----
        self.ingestion = IngestionAgent()
        self.validation = ValidationAgent()
        self.persistence = PersistenceAgent(self.conn)

        # ---- read / plot pipeline ----
        self.retrieval = RetrievalAgent(self.conn)
        self.visualization = VisualizationAgent()

        # ---- RAG pipeline ----
        self.rag = RAGQueryAgent()

        # ---- general chat ----
        self.chat = ChatAgent()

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

    # ---------- GENERAL CHAT ----------
    def run_chat(self, message: str) -> str:
        return self.chat.run(message)
