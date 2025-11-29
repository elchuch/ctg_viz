"""
preprocessing helpers.
"""

import pandas as pd

def drop_na(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove rows with missing values.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        Clean dataframe without NA rows.
    """
    return df.dropna()
