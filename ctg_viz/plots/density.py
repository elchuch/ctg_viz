"""
Simple KDE density plots.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def density_all(df: pd.DataFrame, target: str) -> None:
    """
    KDE density per numeric variable grouped by target.

    Parameters
    ----------
    df : pd.DataFrame
    target : str
    """
    numericas = df.select_dtypes(include="number").columns

    for col in numericas:
        if col == target:
            continue

        plt.figure(figsize=(6,4))
        sns.kdeplot(data=df, x=col, hue=target, fill=True, alpha=0.4)
        plt.title(f"Densidad de {col} por {target}")
        plt.show()
