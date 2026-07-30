# 📊 Food Supply & Demand Optimizer using Machine Learning

## 📌 Overview

The **Food Supply & Demand Optimizer** is a Machine Learning-based application that predicts potential food waste by analyzing historical meal demand data from fulfillment centers. Using a Random Forest Classifier, the system identifies whether a meal is likely to result in food waste, helping organizations optimize inventory, reduce excess food production, and support sustainable food management.

The project combines data preprocessing, feature engineering, machine learning, and visualization techniques to build an intelligent prediction system for demand forecasting and food waste reduction.

---

## 🎯 Objectives

- Predict potential food waste using historical meal demand data.
- Optimize food production and inventory planning.
- Reduce unnecessary food wastage.
- Support data-driven decision-making.
- Demonstrate Machine Learning in supply chain optimization.

---

## ✨ Features

- 📊 Food waste prediction using Machine Learning
- 🤖 Random Forest Classification model
- 📈 Data preprocessing and feature engineering
- 📉 Confusion Matrix visualization
- 📋 Classification Report generation
- 💾 Model serialization using Pickle
- 📂 Automatic model and feature saving
- ⚡ High prediction accuracy (88.96%)

---

## 🛠️ Technologies Used

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Random Forest Classifier

### Data Processing
- Pandas
- NumPy

### Data Visualization
- Matplotlib
- Seaborn

### Model Storage
- Pickle

---

## 📂 Dataset

The project uses three datasets:

- `train.csv`
- `meal_info.csv`
- `fulfilment_center_info.csv`

These datasets are merged to create a comprehensive dataset for food waste prediction.

---

## ⚙️ Data Preprocessing

- Merge multiple datasets
- Generate food waste labels
- One-Hot Encoding of categorical features
- Feature selection
- Train-Test Split

---

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

**Hyperparameters**

- Number of Trees: 200
- Maximum Depth: 15
- Random State: 42

---

## 📊 Model Performance

| Metric | Value |
|---------|--------|
| Algorithm | Random Forest |
| Accuracy | **88.96%** |
| Evaluation | Confusion Matrix |
| Report | Precision, Recall, F1-Score |

---

## 🏗️ Workflow

```text
Historical Meal Data
        │
        ▼
Data Preprocessing
        │
        ▼
Dataset Merging
        │
        ▼
Feature Engineering
        │
        ▼
Categorical Encoding
        │
        ▼
Train-Test Split
        │
        ▼
Random Forest Classifier
        │
        ▼
Food Waste Prediction
        │
        ▼
Model Evaluation
        │
        ▼
Model & Report Saving
```

---

## 📂 Project Structure

```text
Food-Supply-Demand-Optimizer/

├── models/
│   ├── model.pkl
│   └── model_columns.pkl
│
├── static/
│   └── plots/
│       ├── confusion_matrix.png
│       └── classification_report.txt
│
├── fulfilment_center_info.csv
├── meal_info.csv
├── train.csv
├── train_model.py
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/ArunRam12-tech/Food-Supply-Demand-Optimizer.git
```

### Navigate to Project

```bash
cd Food-Supply-Demand-Optimizer
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train the Model

```bash
python train_model.py
```

---

## 📈 Output

The project generates:

- Trained Machine Learning model (`model.pkl`)
- Feature columns (`model_columns.pkl`)
- Confusion Matrix (`confusion_matrix.png`)
- Classification Report (`classification_report.txt`)

---

## 📚 Learning Outcomes

This project helped me gain practical experience in:

- Machine Learning
- Random Forest Classification
- Data Preprocessing
- Feature Engineering
- Model Evaluation
- Data Visualization
- Model Serialization
- Predictive Analytics

---

## 🚀 Future Enhancements

- Real-time demand forecasting
- Streamlit Dashboard
- REST API Integration
- Explainable AI (SHAP/LIME)
- Deep Learning models
- Cloud Deployment
- Time Series Forecasting
- Multi-center optimization

---

## 👨‍💻 Author

**Arun H**

Computer Science Engineering Graduate

### Skills Demonstrated

- Python
- Machine Learning
- Scikit-learn
- Random Forest
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Feature Engineering
- Data Preprocessing

---

⭐ If you found this project useful, consider giving it a star!
