from schemas import ExperimentRow, RetrievalQuery

class RetrievalAgent:
    def __init__(self, conn):
        self.conn = conn

    def _fetch(self, table_name: str):
        cursor = self.conn.cursor(dictionary=True)

        # IMPORTANT: table_name alias, NOT `table`
        sql = f"""
        SELECT
            '{table_name}' AS table_name,
            experiment_id,
            experiment_date,
            x_value,
            y_value
        FROM {table_name}
        """

        cursor.execute(sql)
        return cursor.fetchall()

    def run(self, query: RetrievalQuery) -> list[ExperimentRow]:
        rows = []

        if query.include_experiment_1:
            rows.extend(self._fetch("experiment_1"))

        if query.include_experiment_2:
            rows.extend(self._fetch("experiment_2"))

        return [ExperimentRow(**r) for r in rows]
