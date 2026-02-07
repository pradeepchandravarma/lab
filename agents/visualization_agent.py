import pandas as pd
import matplotlib.pyplot as plt
from schemas import ExperimentRow

class VisualizationAgent:
    def plot_xy(self, rows: list[ExperimentRow]):
        df = pd.DataFrame([r.dict() for r in rows])

        fig, ax = plt.subplots(figsize=(3, 3))

        for table_name, group in df.groupby("table_name"):
            ax.scatter(group["x_value"], group["y_value"], label=table_name)

        ax.set_xlabel("x_value")
        ax.set_ylabel("y_value")
        ax.legend()

        return fig
