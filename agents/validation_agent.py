from schemas import ExperimentInsert

class ValidationAgent:
    def run(self, payload: ExperimentInsert) -> ExperimentInsert:
        if payload.x_value < 0 or payload.y_value < 0:
            raise ValueError("x_value and y_value must be non-negative")

        return payload
