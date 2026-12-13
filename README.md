# Customer Lifetime Value (CLV) Prediction

A machine learning project that estimates future customer spending from historical purchasing behaviour using the Online Retail transaction dataset.

## Project Overview

The project converts transaction-level retail data into customer-level features and trains regression models to predict each customer's spending during a later evaluation period.

**Final model:** Random Forest Regressor

**Prediction target:** `FutureCLV` — customer spending from **1 August 2011 to 24 October 2011**. This is a short-term future-spending proxy, not a prediction of a customer's entire lifetime revenue.

## Models Evaluated

Three regression algorithms were trained and evaluated using a held-out test set:

| Model | MAE (£) | RMSE (£) | R² |
|---|---:|---:|---:|
| Linear Regression | 585.53 | 3,140.90 | 0.4297 |
| Decision Tree Regressor | 749.14 | 3,089.66 | 0.4617 |
| **Random Forest Regressor** | **544.97** | **3,007.20** | **0.5158** |

Random Forest was selected because it achieved the lowest MAE and RMSE and the highest R² score among the evaluated models.

## Features Used

The model uses seven customer-level features:

- `Recency` — days since the customer's latest purchase at the observation snapshot.
- `Frequency` — number of unique invoices.
- `Monetary` — total historical customer spending.
- `Tenure` — days from the customer's first purchase to the snapshot date.
- `TotalQuantity` — total quantity purchased.
- `ProductDiversity` — number of distinct products purchased.
- `AveragePurchaseValue` — historical monetary value divided by invoice frequency.

`CustomerID` is retained for customer identification but excluded from model training.

## Project Structure

```text
Customer-Lifetime-Value-Prediction/
├── dataset/
│   ├── Online_Retail.csv
│   ├── Online_Retail_Cleaned.csv
│   └── CLV_Features.csv
├── notebooks/
│   └── CLV_EDA.ipynb
├── models/
│   ├── random_forest_clv.pkl
│   └── clv_features.pkl
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

If your model files are still stored in `notebooks/models/`, either move that folder to the project root or keep the current location. The Streamlit app supports both locations.

## Run Locally

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Customer-Lifetime-Value-Prediction
```

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Streamlit dashboard

```bash
streamlit run app.py
```

## Dashboard

The Streamlit application contains three sections:

1. **Overview** — project summary, modelling workflow, prediction timeline and selected model.
2. **Predict CLV** — enter customer behaviour and estimate future customer spending.
3. **Model Insights** — compare Linear Regression, Decision Tree and Random Forest using MAE, RMSE and R².

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Plotly
- Jupyter Notebook

## Important Notes

- The model was trained using customer behaviour observed up to **31 July 2011**.
- The target covers spending from **1 August 2011 to 24 October 2011**.
- Monetary values use the currency represented in the source dataset (GBP, shown as £ in the dashboard).
- Predictions are estimates and are most appropriate for customer profiles similar to those in the training data.
- The reported evaluation metrics describe the held-out test set and do not guarantee performance on new customer populations.

## Author

Developed as an academic Predictive Analysis project.
