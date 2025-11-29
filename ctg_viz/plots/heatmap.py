"""
correlation heatmap.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def heatmap_corr(df: pd.DataFrame) -> None:
    """
    Correlation heatmap for numeric variables.

    Parameters
    ----------
    df : pd.DataFrame
    """
    corr = df.corr(numeric_only=True)

    plt.figure(figsize=(10,7))
    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("Mapa de Correlación")
    plt.show()
