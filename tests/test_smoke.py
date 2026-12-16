import os
import py_compile
import glob
import pandas as pd

def test_python_syntax():
    files = ["app.py"] + glob.glob("src/*.py")
    for f in files:
        py_compile.compile(f, doraise=True)

def test_gold_parquet_exists_and_valid():
    gold_path = "data/processed/device_profiles"
    assert os.path.exists(gold_path), "Gold device_profiles folder missing"
    df = pd.read_parquet(gold_path)
    assert len(df) == 500
