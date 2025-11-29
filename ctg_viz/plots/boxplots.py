"""
boxplots.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def boxplot_all(df: pd.DataFrame, target: str) -> None:
    """
    Boxplots by target column.

    Parameters
    ----------
    df : pd.DataFrame
    target : str
        Column used as grouping variable.
    """
    numericas = df.select_dtypes(include="number").columns

    for col in numericas:
        if col == target:
            continue
        plt.figure(figsize=(6,4))
        sns.boxplot(data=df, x=target, y=col)
        plt.title(f"{col} por {target}")
        plt.show()
