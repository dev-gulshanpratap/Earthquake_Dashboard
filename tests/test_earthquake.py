from pathlib import Path
import py_compile
import warnings

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_app_syntax_compiles():
    py_compile.compile(str(ROOT / "app.py"), doraise=True)


def test_dataset_schema_and_values():
    df = pd.read_csv(ROOT / "Earthquake_Cleaned.csv")
    assert len(df) == 1000
    required = {"magnitude", "depth", "latitude", "longitude", "cdi", "mmi", "sig", "gap", "dmin", "nst", "tsunami", "country"}
    assert required.issubset(set(df.columns))
    assert df["magnitude"].notna().all()


def test_scaler_and_random_forest_inference():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        scaler = joblib.load(ROOT / "scaler.pkl")
        model = joblib.load(ROOT / "Earthquake_RF_Model.pkl")

    sample = [[6.2, 25.0, 14.5, 120.5, 6.0, 5.5, 650.0, 35.0, 0.4, 60.0]]
    scaled = scaler.transform(sample)
    pred = model.predict(scaled)
    assert pred[0] in (0, 1)
