
# ==========================================
# PROJET : CYBERAI - DETECTION D'INTRUSIONS
# ==========================================

#  IMPORTATION DES BIBLIOTHEQUES

import pandas as pd
import numpy as np
import glob
import os
import joblib
import matplotlib.pyplot as plt
import seaborn as sns


from pathlib import Path

from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

from xgboost import XGBClassifier


# ==========================================
# CONFIGURATION
# ==========================================


BASE_DIR = Path(__file__).resolve().parent

DATASET_DIR = BASE_DIR / "dataset"
MODELS_DIR = BASE_DIR / "models"

# ==========================================
# CHARGEMENT ET FUSION DES DONNEES
# ==========================================

def load_data():

    files = list(DATASET_DIR.glob("*.csv"))

    if not files:
        raise FileNotFoundError("Aucun fichier CSV trouvé !")

    dataframes = []

    for file in files:

        print(f"Chargement : {file.name}")

        df = pd.read_csv(
            file,
            encoding="utf-8-sig",
            low_memory=False
        )

        # Nettoyer les noms des colonnes
        df.columns = df.columns.str.strip()

        dataframes.append(df)

    # Fusionner les 8 fichiers
    data = pd.concat(dataframes, ignore_index=True)

    print("\nFusion terminée !")
    print("Nombre de fichiers :", len(files))
    print("Dimensions :", data.shape)

    return data

# ==========================================
# NETTOYAGE DES DONNEES
# ==========================================

def clean_data(data):

    # Supprimer les espaces dans les labels
    data["Label"] = data["Label"].astype(str).str.strip()

    # Remplacer les valeurs infinies
    data.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Supprimer les lignes sans label
    data.dropna(subset=["Label"], inplace=True)

    # Supprimer les doublons
    data.drop_duplicates(inplace=True)

    print("\nNettoyage terminé !")
    print("Dimensions finales :", data.shape)

    return data

# ==========================================
# PREPARATION DES DONNEES
# ==========================================

def prepare_data(data):

    # Nettoyer les noms des colonnes
    data.columns = data.columns.str.strip()

    # Vérifier la présence de la colonne Label
    if "Label" not in data.columns:
        raise ValueError("La colonne Label est introuvable !")

    # Supprimer les colonnes entièrement vides
    data.dropna(axis=1, how="all", inplace=True)

    # Supprimer les colonnes dupliquées
    data = data.loc[:, ~data.columns.duplicated()]

    # Transformer les labels en deux catégories
    data["Label"] = data["Label"].apply(
        lambda x: 0 if str(x).strip().upper() == "BENIGN" else 1
    )

    # Convertir les caractéristiques en valeurs numériques
    X = data.drop(columns=["Label"]).copy()

    for col in X.columns:
        X[col] = pd.to_numeric(X[col], errors="coerce")

    # Remplacer les valeurs infinies
    X.replace([np.inf, -np.inf], np.nan, inplace=True)


    # Supprimer les colonnes qui restent entièrement vides
    X.dropna(axis=1, how="all", inplace=True)

    y = data["Label"]

    print("\nPréparation terminée !")
    print("Nombre de caractéristiques :", X.shape[1])
    print("Nombre de lignes :", X.shape[0])
    print("\nRépartition des classes :")
    print(y.value_counts())

    return X, y


# ==========================================
# SEPARATION TRAIN / TEST
# ==========================================

def split_data(X, y):

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Échantillon d'entraînement : 500 000 lignes
    X_train, _, y_train, _ = train_test_split(
        X_train,
        y_train,
        train_size=500000,
        random_state=42,
        stratify=y_train
    )

    # Échantillon de test : 200 000 lignes
    X_test, _, y_test, _ = train_test_split(
        X_test,
        y_test,
        train_size=200000,
        random_state=42,
        stratify=y_test
    )

    # Conversion en float32 pour réduire la mémoire
    X_train = X_train.astype(np.float32)
    X_test = X_test.astype(np.float32)

    # Imputation : apprentissage uniquement sur train
    imputer = SimpleImputer(strategy="median")

    X_train = imputer.fit_transform(X_train)
    X_test = imputer.transform(X_test)

    print("Séparation terminée !")
    print("Train :", X_train.shape)
    print("Test :", X_test.shape)

    return X_train, X_test, y_train, y_test, imputer


# ==========================================
# MODELE 1 : RANDOM FOREST
# ==========================================

def train_random_forest(X_train, y_train):

    print("\nEntraînement Random Forest...")

    rf_model = RandomForestClassifier(
        n_estimators=100,
        max_depth=20,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    )

    rf_model.fit(X_train, y_train)

    print("Random Forest entraîné avec succès !")

    return rf_model

# ==========================================
# MODELE 2 : XGBOOST
# ==========================================

def train_xgboost(X_train, y_train):

    print("\nEntraînement XGBoost...")

    xgb_model = XGBClassifier(
        n_estimators=100,
        max_depth=8,
        learning_rate=0.1,
        random_state=42,
        eval_metric="logloss",
        n_jobs=4,
        tree_method="hist"
    )

    xgb_model.fit(X_train, y_train)

    print("XGBoost entraîné avec succès !")

    return xgb_model



    



# ==========================================
# EVALUATION DES MODELES
# ==========================================

def evaluate_model(model, X_test, y_test, name):

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    print(f"\n========== {name} ==========")
    print(f"Accuracy  : {accuracy:.5f}")
    print(f"Precision : {precision:.5f}")
    print(f"Recall    : {recall:.5f}")
    print(f"F1-score  : {f1:.5f}")

    print("\nRapport de classification :")
    print(classification_report(y_test, predictions))

    return {
        "Modèle": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1
    }


# ==========================================
# COMPARAISON DES MODELES
# ==========================================

def compare_models(rf_model, xgb_model, X_test, y_test):

    results = []

    # Evaluation Random Forest
    results.append(
        evaluate_model(
            rf_model, X_test, y_test, "Random Forest"
        )
    )

    # Evaluation XGBoost
    results.append(
        evaluate_model(
            xgb_model, X_test, y_test, "XGBoost"
        )
    )

    # Création du tableau
    results_df = pd.DataFrame(results)

    print("\n========== COMPARAISON FINALE ==========")
    print(results_df.to_string(index=False))

    # Sauvegarder les résultats
    results_df.to_csv(
        MODELS_DIR / "comparaison_modeles.csv",
        index=False
    )

    return results_df

# ==========================================
# MATRICES DE CONFUSION
# ==========================================
def plot_confusion_matrices(rf_model, xgb_model, X_test, y_test):

    models = {
        "Random Forest": rf_model,
        "XGBoost": xgb_model
    }

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    for ax, (name, model) in zip(axes, models.items()):

        predictions = model.predict(X_test)

        cm = confusion_matrix(y_test, predictions)

        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues",
            xticklabels=["Normal", "Malveillant"],
            yticklabels=["Normal", "Malveillant"],
            ax=ax
        )

        ax.set_title(name)
        ax.set_xlabel("Prédictions")
        ax.set_ylabel("Valeurs réelles")

    plt.tight_layout()

    plt.savefig(
        MODELS_DIR / "matrices_confusion.png",
        dpi=300
    )

    plt.show()

# ==========================================
# EXECUTION 
# ==========================================


if __name__ == "__main__":

    # Chargement et préparation
    data = load_data()
    data = clean_data(data)

    X, y = prepare_data(data)

    X_train, X_test, y_train, y_test, imputer = split_data(X, y)

    # Entrainement Random Forest
    rf_model = train_random_forest(X_train, y_train)

    # Entrainement XGBoost
    xgb_model = train_xgboost(X_train, y_train)

    # Comparaison des deux modèles
    results = compare_models(
        rf_model,
        xgb_model,
        X_test,
        y_test
    )

    # Sauvegarde des modèles
    joblib.dump(rf_model, MODELS_DIR / "random_forest.pkl")
    joblib.dump(xgb_model, MODELS_DIR / "xgboost.pkl")
    joblib.dump(imputer, MODELS_DIR / "imputer.pkl")

    print("\nTous les modèles sont sauvegardés !")

    # Affichage des matrices de confusion
    plot_confusion_matrices(rf_model, xgb_model, X_test, y_test)
