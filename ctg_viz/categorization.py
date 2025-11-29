"""
Column classification helpers.
"""

import pandas as pd


def classify_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Classify columns into numeric, categorical, and discrete.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
        Summary of column types.
    """
    resumen = []

    for col in df.columns:
        tipo = "numeric" if pd.api.types.is_numeric_dtype(df[col]) else "categorical"

        if tipo == "numeric" and df[col].nunique() <= 10:
            tipo = "discrete"

        resumen.append({"column": col, "type": tipo})

    return pd.DataFrame(resumen)
