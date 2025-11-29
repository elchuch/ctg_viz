"""
utility functions.
"""

import pandas as pd


def numeric_columns(df: pd.DataFrame) -> list:
    """
    Return numeric columns.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    list
        Numeric column names.
    """
    return df.select_dtypes(include="number").columns.tolist()
