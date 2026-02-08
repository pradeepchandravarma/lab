from schemas import ExperimentRow, RetrievalQuery

class RetrievalAgent:
    def __init__(self, container):
        self.container = container

    def run(self, query: RetrievalQuery) -> list[ExperimentRow]:
        tables = []
        if query.include_experiment_1:
            tables.append("experiment_1")
        if query.include_experiment_2:
            tables.append("experiment_2")

        if not tables:
            return []

        sql = """
        SELECT c.table_name, c.experiment_id, c.experiment_date, c.x_value, c.y_value
        FROM c
        WHERE c.table_name IN ({})
        """.format(",".join(f"'{t}'" for t in tables))

        rows = self.container.query_items(
            query=sql,
            enable_cross_partition_query=True
        )

        return [ExperimentRow(**r) for r in rows]
