# 🛡️ CyberAI – Système intelligent de détection des intrusions réseau

<p align="center">
  **Détection intelligente des cyberattaques grâce au Machine Learning**
</p>

---

## 📌 1. Présentation du projet

**CyberAI** est un projet de cybersécurité basé sur l'intelligence artificielle et le Machine Learning.

Son objectif est de développer un système intelligent capable d'analyser des données de trafic réseau afin de distinguer les activités normales des activités potentiellement malveillantes.

Le projet repose sur deux algorithmes de classification :

- Random Forest
- XGBoost

Les deux modèles sont entraînés sur un dataset de trafic réseau, puis évalués et comparés afin d'identifier celui qui offre les meilleures performances pour la détection des intrusions.

CyberAI constitue le moteur de détection d'un futur système NIDS (*Network Intrusion Detection System*).

## 🎯 2. Objectifs du projet

Les principaux objectifs sont :

- Analyser et traiter des données de trafic réseau.
- Identifier les comportements normaux et malveillants.
- Développer des modèles de Machine Learning.
- Comparer les performances de plusieurs algorithmes.
- Évaluer la capacité de détection des cyberattaques.
- Préparer une base pour le développement d'un système intelligent de détection d'intrusions.

## 🧠 3. Algorithmes utilisés

### Random Forest

Random Forest est un algorithme d'apprentissage supervisé qui utilise plusieurs arbres de décision pour effectuer une classification.

Il permet de combiner les prédictions de plusieurs arbres afin d'obtenir une décision finale.

### XGBoost

XGBoost est un algorithme basé sur le Gradient Boosting.

Il construit successivement des arbres de décision afin d'améliorer les prédictions et de réduire les erreurs du modèle.

### Comparaison

Les deux modèles sont évalués à l'aide des métriques suivantes :

| Métrique | Description |
|---|---|
| Accuracy | Proportion des prédictions correctes |
| Precision | Fiabilité des prédictions positives |
| Recall | Capacité à détecter les attaques |
| F1-score | Équilibre entre Precision et Recall |

## 📂 4. Dataset

Le projet utilise le dataset **CIC-IDS-2017**, qui contient des données de trafic réseau normales et malveillantes.

Les données sont fournies sous forme de fichiers CSV.

Le traitement comprend :

1. Chargement des fichiers CSV.
2. Fusion des différents fichiers.
3. Nettoyage des données.
4. Traitement des valeurs manquantes et infinies.
5. Préparation des caractéristiques.
6. Transformation des labels en classes :
   - `0` : trafic normal (BENIGN).
   - `1` : trafic malveillant.

**Remarque :** les fichiers du dataset ne sont pas hébergés dans ce dépôt GitHub en raison de leur taille.

## ⚙️ 5. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Pandas | Manipulation des données |
| NumPy | Calcul numérique |
| Scikit-learn | Machine Learning |
| XGBoost | Classification |
| Matplotlib | Visualisation |
| Seaborn | Graphiques et matrices de confusion |
| Joblib | Sauvegarde des modèles |
| Git / GitHub | Gestion du projet |

## 🏗️ 6. Architecture du projet

```text
CyberAI/
│
├── DATASET/
│   ├── Monday.csv
│   ├── Tuesday.csv
│   ├── Wednesday.csv
│   └── ...
│
├── models/
│   ├── random_forest.pkl
│   ├── xgboost.pkl
│   └── imputer.pkl
│
├── cyberai.py
├── README.md
└── .gitignore
```

*Les dossiers DATASET et models sont conservés localement et exclus du dépôt GitHub.*

## 🚀 7. Installation

### Prérequis

- Python 3.10 ou version compatible avec les bibliothèques utilisées.
- Visual Studio Code ou un autre éditeur Python.
- Dataset CIC-IDS-2017.
- Git.

### Étape 1 : Cloner le projet

```bash
git clone URL_DU_DEPOT
```

```bash
cd CyberAI
```

### Étape 2 : Créer un environnement virtuel

```bash
python -m venv venv
```

Activation sous Windows :

```bash
venv\Scripts\activate
```

### Étape 3 : Installer les dépendances

```bash
pip install pandas numpy scikit-learn xgboost matplotlib seaborn joblib
```

## ▶️ 8. Exécution du projet

1. Télécharger le dataset CIC-IDS-2017.
2. Placer les fichiers CSV dans le dossier `DATASET`.
3. Vérifier les chemins des fichiers dans la configuration.
4. Exécuter le programme :

```bash
python cyberai.py
```

Le programme effectue le chargement et la préparation des données, entraîne les modèles et permet de comparer leurs performances.

Les modèles entraînés peuvent être sauvegardés localement au format `.pkl`.

## 📊 9. Évaluation des modèles

Les performances de Random Forest et XGBoost sont comparées à l'aide de plusieurs indicateurs :

- Accuracy
- Precision
- Recall
- F1-score

Le projet prévoit également l'utilisation des matrices de confusion pour analyser :

- True Positive (TP)
- True Negative (TN)
- False Positive (FP)
- False Negative (FN)

Ces indicateurs permettent notamment d'étudier les attaques correctement détectées et les attaques manquées.

## 🔮 10. Perspectives d'évolution

Les prochaines améliorations envisagées sont :

- Optimisation des hyperparamètres.
- Analyse approfondie des faux positifs et faux négatifs.
- Validation sur des données réellement inédites.
- Ajout des courbes ROC et calcul de l'AUC.
- Développement d'une interface graphique de surveillance.
- Intégration future à un environnement réseau réel.
- Génération d'alertes en cas de détection d'activités suspectes.

## ⚠️ 11. Limites actuelles

CyberAI est actuellement un projet expérimental de classification du trafic réseau à partir de données historiques.

Il ne constitue pas encore un système NIDS opérationnel capable de surveiller automatiquement un réseau en temps réel.

Les performances obtenues sur le dataset doivent également être validées sur des données indépendantes avant toute utilisation en production.

## 👨‍💻 12. Auteur

**Nom :** TARAK abdurrahmane
          NASSIB Walid

**Formation :** Informatique décisionnelle et science des données

**Établissement :** École Supérieure de Technologie d'Essaouira

**Année universitaire :** 2026–2027

---

<p align="center">
  🛡️ **CyberAI – Artificial Intelligence for Network Security**
</p>

<p align="center">
  *Building smarter cybersecurity through Machine Learning.*
</p>
