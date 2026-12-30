"""Small functions shared by the notebooks."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# bd2 is synthetic (its price is computed with a formula); bd_merged = bd1 + bd3 + bd4
DATASETS = ["bd1", "bd2", "bd3", "bd4", "bd_merged"]

# Explanatory columns available in each dataset
COLUMNS = {
    "bd1": ["brand", "model", "age", "mileage_km", "fuel", "transmission",
            "engine_l", "power_hp", "accident", "clean_title"],
    "bd2": ["brand", "model", "age", "mileage_km", "fuel", "transmission",
            "engine_l", "doors", "owners"],
    "bd3": ["model", "age", "mileage_km", "fuel", "transmission"],  # Honda only
    "bd4": ["brand", "model", "age", "mileage_km", "fuel", "transmission",
            "engine_l", "tax", "mpg"],
    "bd_merged": ["brand", "model", "age", "mileage_km", "fuel", "transmission",
                  "engine_l", "source"],
}

# Every new column must be added to one of these two lists
TEXT = ["brand", "model", "fuel", "transmission", "accident", "clean_title", "source"]
NUMBERS = ["age", "year", "mileage_km", "engine_l", "power_hp", "doors", "owners", "tax", "mpg"]


def load(name):
    """Return the train and test parts of a dataset (split fixed in notebook 01)."""
    df = pd.read_csv(f"data/{name}.csv", dtype={c: str for c in TEXT})
    return df[df["split"] == "train"], df[df["split"] == "test"]


def preprocessing(columns):
    """Numbers: missing values -> median, then scaling.
    Text: missing values -> 'unknown', then one 0/1 column per category
    (categories seen fewer than 20 times are grouped together)."""
    not_listed = [c for c in columns if c not in TEXT and c not in NUMBERS]
    if not_listed:
        raise ValueError(f"Unknown columns: {not_listed}. Add them to TEXT (categories) "
                         "or to NUMBERS (quantities) in dalas_utils.py.")
    text = [c for c in columns if c in TEXT]
    numbers = [c for c in columns if c in NUMBERS]
    return ColumnTransformer([
        ("numbers", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numbers),
        ("text", make_pipeline(SimpleImputer(strategy="constant", fill_value="unknown"),
                               OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20)), text),
    ], sparse_threshold=0)


def scores(log_true, log_pred):
    """The models predict the log of the price: we go back to euros to compute the scores.
    R2_log is the R² on the log price, comparable with the cross-validation R²."""
    true, pred = np.exp(log_true), np.exp(log_pred)
    return {
        "R2": r2_score(true, pred),
        "RMSE": np.sqrt(mean_squared_error(true, pred)),
        "MAE": mean_absolute_error(true, pred),
        "MAPE": np.mean(np.abs(true - pred) / true) * 100,
        "R2_log": r2_score(log_true, log_pred),
    }
