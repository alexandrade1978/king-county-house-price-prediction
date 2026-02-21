# King County House Price Prediction Project

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white" alt="Jupyter Notebook">
  <img src="https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white" alt="Scikit-Learn">
  <img src="https://img.shields.io/badge/CatBoost-Gradient%20Boosting-00599C" alt="CatBoost">
  <img src="https://img.shields.io/badge/XGBoost-Experiments-EC6B23" alt="XGBoost">
</p>

## Table of Contents

- [King County House Price Prediction Project](#king-county-house-price-prediction-project)
- [Table of Contents](#table-of-contents)
- [1. Project Overview](#1-project-overview)
- [2. Dataset and Artifact Policy](#2-dataset-and-artifact-policy)
- [3. Repository Structure](#3-repository-structure)
- [4. How to Reproduce the Analysis](#4-how-to-reproduce-the-analysis)
  - [4.1. Clone the repository](#41-clone-the-repository)
  - [4.2. Create and activate virtual environment](#42-create-and-activate-virtual-environment)
  - [4.3. Install dependencies](#43-install-dependencies)
  - [4.4. Prepare local data](#44-prepare-local-data)
  - [4.5. Run notebooks (recommended order)](#45-run-notebooks-recommended-order)
- [5. Analysis Outline](#5-analysis-outline)
- [6. Reusable Utility Module](#6-reusable-utility-module)
- [7. Reports](#7-reports)
- [8. Technology Stack](#8-technology-stack)
- [9. Authors](#9-authors)

End-to-end house price regression workflow for King County including EDA, feature engineering, CatBoost modeling, and XGBoost benchmarking.

---

## 1. Project Overview

This project compares multiple regression approaches for predicting house prices in King County with a notebook-first workflow.

Main goals:

- Analyze and understand the housing dataset.
- Build and evaluate baseline and advanced regression models.
- Compare CatBoost and XGBoost experiments.
- Export trained models and report-ready visual outputs.
- Keep reusable code centralized in `utils/`.

---

## 2. Dataset and Artifact Policy

Main local dataset files used by notebooks:

- `data/king_ country_ houses_aa.csv` (raw dataset)
- `data/df_fe.csv` (feature-engineered dataset)

Repository policy:

- `data/` and `models/` are configured as local-only in `.gitignore`.
- Trained artifacts and experiment outputs are kept local.
- The remaining project files are intended to be versioned on GitHub.
- Shareable outputs should go to `reports/` and visual figures to `images/`.

---

## 3. Repository Structure

```text
king-county-price-predict/
├── data/                      # Local datasets (not tracked)
├── models/                    # Local trained model artifacts (not tracked)
├── notebooks/
│   ├── 01_eda_analysis.ipynb
│   ├── 02_catboost_model.ipynb
│   ├── 03_xgboost_experiments.ipynb
│   ├── 04_random_forest_experiments.ipynb
│   ├── 99_model_benchmark_legacy.ipynb
│   ├── catboost_info/
│   └── Xgboost_regressor_experiments_files/
├── images/                    # Figures/plots for sharing
│   ├── Catboost.png
│   └── Xgboost_regressor_experiments_117_1.png
├── reports/                   # Report-ready outputs
│   └── kingcountry-oficial-document.pdf
├── utils/
│   ├── __init__.py
│   └── ml_utils.py
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 4. How to Reproduce the Analysis

### 4.1. Clone the repository

```bash
git clone <your-repo-url>
cd king-county-price-predict
```

### 4.2. Create and activate virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4.3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4.4. Prepare local data

Ensure the following files are present locally:

```text
data/king_ country_ houses_aa.csv
data/df_fe.csv
```

### 4.5. Run notebooks (recommended order)

```text
1. notebooks/01_eda_analysis.ipynb
2. notebooks/02_catboost_model.ipynb
3. notebooks/03_xgboost_experiments.ipynb
4. notebooks/04_random_forest_experiments.ipynb
```

---

## 5. Analysis Outline

The notebook pipeline covers:

1. **Exploratory data analysis**
   - Data profiling and distribution checks.
   - Outlier and data quality inspection.

2. **Feature engineering and regression modeling**
   - Creation of spatial and interaction features.
   - CatBoost training and evaluation.

3. **Model benchmarking**
   - Cross-validation against baseline regressors.
   - XGBoost and Random Forest experimentation.

4. **Reporting and export**
   - Export model artifacts to `models/`.
   - Save figures to `images/` and summaries to `reports/`.

---

## 6. Reusable Utility Module

This repository includes reusable helper functions in `utils/ml_utils.py` for metrics and model evaluation consistency across notebooks.

---

## 7. Reports

- Final communication artifacts should be stored in `reports/`.
- Tables can be stored in `reports/tables/`.
- Presentation material can be stored in `reports/presentation/`.

---

## 8. Technology Stack

- Python 3.x
- Jupyter Notebook
- pandas, NumPy
- scikit-learn
- CatBoost
- XGBoost
- matplotlib, seaborn, plotly

---

## 9. Authors

- Alexandre Andrade - https://github.com/alexandrade1978
- Eya Cherif - https://github.com/echerif18
- Marius Goeren - https://github.com/MariusGoeren
