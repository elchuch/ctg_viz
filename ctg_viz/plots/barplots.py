"""
 barplots.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def barplot_counts(df: pd.DataFrame, col: str) -> None:
    """
    Simple count barplot.

    Parameters
    ----------
    df : pd.DataFrame
    col : str
        Categorical column.
    """
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x=col)
    plt.title(f"Frecuencia de {col}")
    plt.show()
