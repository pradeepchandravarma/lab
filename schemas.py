from pydantic import BaseModel
from typing import Literal
from datetime import date

class ExperimentInsert(BaseModel):
    table_name: Literal["experiment_1", "experiment_2"]
    experiment_id: int
    experiment_date: date
    x_value: int
    y_value: int


class ExperimentRow(BaseModel):
    table_name: Literal["experiment_1", "experiment_2"]
    experiment_id: int
    experiment_date: date
    x_value: int
    y_value: int


class RetrievalQuery(BaseModel):
    include_experiment_1: bool = True
    include_experiment_2: bool = True
