# Vendor Invoice Intelligence System

### AI-Driven Freight Cost Prediction & Invoice Risk Flagging

This project implements an **end-to-end machine learning system** designed to support finance and logistics teams by forecasting costs and identifying operational risks.

---

## 📌 Table of Contents
- [Project Overview](#project-overview)
- [Business Objectives](#business-objectives)
- [Data Sources](#data-sources)
- [Exploratory Data Analysis](#exploratory-data-analysis)
- [Models Used](#models-used)
- [Evaluation Metrics](#evaluation-metrics)
- [Application Settings](#application-settings)
- [Project Structure](#project-structure)
- [How to Run This Project](#how-to-run-this-project)

---

## 📌 Project Overview
This system utilizes historical vendor data to provide two core functionalities:
1. **Predicting expected freight cost** for vendor invoices to support budgeting.
2. **Flagging high-risk invoices** that require manual review due to abnormal cost, freight, or operational patterns.

## 🎯 Business Objectives
* **Freight Cost Prediction (Regression):** Predict the expected freight cost for a vendor invoice using quantity and invoice value. This helps in landed cost analysis and procurement planning.
* **Invoice Risk Flagging (Classification):** Detect anomalies where the invoice amount significantly differs from the actual item value, reducing financial leakage.

## 📂 Data Sources
Data is stored in a relational SQLite database (`data/inventory.db`) containing the following tables:
* `vendor_invoice` — Financial and timing data.
* `purchases` — Item-level purchase details.
* `purchase_prices` — Reference purchase prices.

## 📊 Exploratory Data Analysis (EDA)
EDA focused on business-critical questions:
* Relationship between freight cost and invoice quantity.
* Concentration of financial exposure across different vendors.
* Delay patterns between PO date and receiving date.

## 🤖 Models Used

### Regression (Freight Prediction)
* Linear Regression (Baseline)
* Decision Tree Regressor
* **Random Forest Regressor (Final Model)**

### Classification (Invoice Flagging)
* Logistic Regression (Baseline)
* Decision Tree Classifier
* **Random Forest Classifier (Final Model with GridSearchCV)**

## 📈 Evaluation Metrics

### Freight Prediction (Regression)
* **MAE:** 26.13 (Mean Absolute Error)
* **RMSE:** 134.79 (Root Mean Squared Error)
* **R² Score:** 0.96 (Coefficient of Determination)

### Invoice Flagging (Classification)
* **Accuracy:** 0.98
* **Precision, Recall, F1-Score**
* **Classification Report**

---

## 💻 Application
The system includes a **Streamlit Portal** for internal users to interact with the models in real-time.

### 🖼️ Portal Preview
The portal allows users to input invoice details and get immediate predictions for Freight costs or Risk Flags.

---

## 📂 Project Structure
```text
├── data/                       # SQLite Database
├── Freight_cost_prediction/    # Freight model training scripts
│   ├── models/                 # Saved models
│   ├── train.py                # Training script
│   └── ...
├── invoice_flagging/           # Invoice flagging training scripts
│   ├── models/                 # Saved models
│   ├── train.py                # Training script
│   └── ...
├── inference/                  # Inference logic for the portal
│   ├── models/                 # Production-ready models
│   └── ...
├── app.py                      # Main Streamlit Application
└── .gitignore                  # Project exclusions
```

---

## 🚀 How to Run This Project

1. **Install Dependencies**:
   ```bash
   pip install streamlit pandas scikit-learn plotly joblib
   ```

2. **Run the Models**:
   Train the models by running the `train.py` scripts in their respective folders.

3. **Launch the Portal**:
   ```bash
   streamlit run app.py
   ```

---

## 👤 Author & Contact
**Project Dev**: Ashu
**Platform**: Windows
**Tech Stack**: Python, Scikit-Learn, Streamlit, SQLite
