import pandas as pd
from ctg_viz.preprocessing import drop_na

def test_drop_na_basic():
    df = pd.DataFrame({
        "a": [1, None, 3],
        "b": [10, 20, None]
    })

    result = drop_na(df)

    assert result.isna().sum().sum() == 0
    assert isinstance(result, pd.DataFrame)

