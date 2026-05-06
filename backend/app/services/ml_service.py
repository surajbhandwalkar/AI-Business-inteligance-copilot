import joblib
from pathlib import Path
import numpy as np

MODEL_DIR = Path(__file__).resolve().parents[2] / 'models'
MODEL_DIR.mkdir(parents=True, exist_ok=True)
CHURN_PATH = MODEL_DIR / 'churn.pkl'
SALES_PATH = MODEL_DIR / 'sales.pkl'


def ensure_models():
    # Train simple placeholder models if missing
    if not CHURN_PATH.exists() or not SALES_PATH.exists():
        _train_dummy_models()


def _train_dummy_models():
    from sklearn.linear_model import LogisticRegression, LinearRegression
    from sklearn.datasets import make_classification

    Xc, yc = make_classification(n_samples=500, n_features=10, random_state=1)
    clf = LogisticRegression(max_iter=200)
    clf.fit(Xc, yc)
    joblib.dump(clf, CHURN_PATH)

    # sales as regression on random data
    Xr = np.arange(100).reshape(-1, 1)
    yr = Xr.ravel() * 1.5 + 20
    reg = LinearRegression()
    reg.fit(Xr, yr)
    joblib.dump(reg, SALES_PATH)


def predict_churn(features: dict) -> float:
    # features -> list/array
    if not CHURN_PATH.exists():
        ensure_models()
    clf = joblib.load(CHURN_PATH)
    arr = _features_to_array(features, expected=10)
    prob = float(clf.predict_proba([arr])[0, 1])
    return prob


def predict_sales(features: dict) -> float:
    if not SALES_PATH.exists():
        ensure_models()
    reg = joblib.load(SALES_PATH)
    arr = _features_to_array(features, expected=1)
    val = float(reg.predict([arr])[0])
    return val


def _features_to_array(features: dict, expected: int):
    # naive conversion: sort keys, take values
    if isinstance(features, dict):
        vals = list(features.values())
    elif isinstance(features, (list, tuple)):
        vals = list(features)
    else:
        vals = [features]
    # pad or trim
    arr = np.array(vals, dtype=float)
    if arr.size < expected:
        padded = np.zeros(expected, dtype=float)
        padded[: arr.size] = arr
        return padded
    return arr[:expected]
