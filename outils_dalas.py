"""Petites fonctions communes aux notebooks 02, 03 et 04."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

BASES = ["bd1", "bd2", "bd3", "bd4", "bd_merged"]

# Colonnes explicatives disponibles dans chaque base
COLONNES = {
    "bd1": ["marque", "modele", "age", "kilometrage", "carburant", "transmission",
            "cylindree_l", "puissance_hp", "accident", "titre_propre"],
    "bd2": ["marque", "modele", "age", "kilometrage", "carburant", "transmission",
            "cylindree_l", "portes", "nb_proprietaires"],
    "bd3": ["modele", "age", "kilometrage", "carburant", "transmission"],  # que des Honda
    "bd4": ["marque", "modele", "age", "kilometrage", "carburant", "transmission",
            "cylindree_l", "taxe", "mpg"],
    "bd_merged": ["marque", "modele", "age", "kilometrage", "carburant", "transmission",
                  "cylindree_l", "source"],
}

TEXTE = ["marque", "modele", "carburant", "transmission", "source"]


def charger(nom):
    """Renvoie le train et le test d'une base (découpage fixé dans le notebook 01)."""
    df = pd.read_csv(f"data/{nom}.csv")
    return df[df["jeu"] == "train"], df[df["jeu"] == "test"]


def preparation(colonnes):
    """Nombres : valeurs manquantes -> médiane, puis mise à l'échelle.
    Textes : valeurs manquantes -> 'inconnu', puis une colonne 0/1 par modalité
    (les modalités vues moins de 20 fois sont regroupées)."""
    textes = [c for c in colonnes if c in TEXTE]
    nombres = [c for c in colonnes if c not in TEXTE]
    return ColumnTransformer([
        ("nombres", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), nombres),
        ("textes", make_pipeline(SimpleImputer(strategy="constant", fill_value="inconnu"),
                                 OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20)), textes),
    ], sparse_threshold=0)


def scores(log_vrai, log_pred):
    """Les modèles prédisent le log du prix : on revient en euros pour les scores."""
    vrai, pred = np.exp(log_vrai), np.exp(log_pred)
    return {
        "R2": r2_score(vrai, pred),
        "RMSE": np.sqrt(mean_squared_error(vrai, pred)),
        "MAE": mean_absolute_error(vrai, pred),
        "MAPE": np.mean(np.abs(vrai - pred) / vrai) * 100,
    }
