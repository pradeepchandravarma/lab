from schemas import ExperimentInsert

class PersistenceAgent:
    def __init__(self, container):
        self.container = container

    def run(self, payload: ExperimentInsert):
        doc = {
            "id": str(payload.experiment_id),
            "table_name": payload.table_name,
            "experiment_id": payload.experiment_id,
            "experiment_date": payload.experiment_date.isoformat(),
            "x_value": payload.x_value,
            "y_value": payload.y_value,
        }

        self.container.upsert_item(doc)
