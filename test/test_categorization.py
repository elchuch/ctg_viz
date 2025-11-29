import pandas as pd
from ctg_viz.categorization import classify_columns

def test_classify_columns_basic():
    df = pd.DataFrame({
        "edad": [10, 20, 30,45,67,77,12,89,40,21,43],
        "ciudad": ["A", "B", "C","D","F","J","W","Q","T","Y","X"]})
    result = classify_columns(df)

    tipos = result.set_index("column")["type"].to_dict()

    assert tipos["edad"] == "numeric"
    assert tipos["ciudad"] == "categorical"
