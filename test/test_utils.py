import pandas as pd
from ctg_viz.utils import numeric_columns

def test_numeric_columns_basic():
    df = pd.DataFrame({
        "x": [1, 2, 3],
        "y": [1.5, 2.5, 3.5],
        "z": ["a", "b", "c"]
    })

    cols = numeric_columns(df)

    assert "x" in cols
    assert "y" in cols
    assert "z" not in cols
