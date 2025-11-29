"""
Basic histograms.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def hist_all(df: pd.DataFrame) -> None:
    """
    Plot histograms for all numeric columns.

    Parameters
    ----------
    df : pd.DataFrame
    """
    numericas = df.select_dtypes(include="number").columns

    for col in numericas:
        plt.figure(figsize=(6,4))
        sns.histplot(df[col], bins=20, color="steelblue")
        plt.title(col)
        plt.show()
