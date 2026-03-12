# 🌍 Analyse de la Sécurité Alimentaire (Indicateur rCSI)
### Focus : Burkina Faso & République Centrafricaine

## 📌 Présentation du Projet
Ce projet utilise **Python** pour analyser les données de la HungerMap du **PAM (Programme Alimentaire Mondial)**. L'objectif est de comparer les stratégies d'adaptation (rCSI) des ménages face à l'insécurité alimentaire.

## 🛠️ Stack Technique
* **Langage :** Python 3.12
* **Bibliothèques :** Pandas (Data Wrangling), Seaborn & Matplotlib (Visualisation)
* **Indicateur :** rCSI (Reduced Coping Strategies Index)

## 📊 Résultats Clés
Le script `report_gen.py` automatise :
1. La fusion des données multisources.
2. Le calcul de la prévalence moyenne par pays.
3. La génération d'une comparaison visuelle (disponible dans le dossier `/outputs`).

> **Constat :** L'analyse montre une vulnérabilité accrue en RCA par rapport au Burkina Faso sur la période étudiée, avec un recours plus fréquent aux stratégies de crise.

## 🚀 Comment exécuter le projet
1. Installez les dépendances : `pip install pandas seaborn matplotlib`
2. Lancez l'analyse : `python report_gen.py`