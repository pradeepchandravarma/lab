from schemas import ExperimentInsert

class PersistenceAgent:
    def __init__(self, conn):
        self.conn = conn

    def run(self, payload: ExperimentInsert):
        cursor = self.conn.cursor()

        sql = f"""
        INSERT INTO {payload.table_name}
        (experiment_id, experiment_date, x_value, y_value)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            payload.experiment_id,
            payload.experiment_date,
            payload.x_value,
            payload.y_value
        ))

        self.conn.commit()
