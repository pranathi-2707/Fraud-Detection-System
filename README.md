# Fraud Detection System

## Project Overview

This project detects fraudulent financial transactions using Machine Learning and a Streamlit web application.

## Dataset

PaySim Mobile Money Fraud Dataset

## Features

The model uses the following transaction details:

- Transaction Type
- Amount
- Sender Balance Before
- Sender Balance After
- Receiver Balance Before
- Receiver Balance After

## Machine Learning Workflow

1. Data Cleaning
2. Exploratory Data Analysis (EDA)
3. Label Encoding
4. Train-Test Split
5. Random Forest Classifier Training
6. Model Evaluation

## Results

| Metric | Score |
|----------|----------|
| Precision | 98% |
| Recall | 78% |
| F1 Score | 87% |

## Deployment

Built using Streamlit.

## Installation

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python -m streamlit run app.py
```

## Dataset Information

The dataset used for training is not included in this repository because it exceeds GitHub's file size limit.

Dataset: PaySim Mobile Money Fraud Dataset

Place the dataset inside:

```text
data/PS_20174392719_1491204439457_log.csv
```

## Project Structure

```text
Fraud-Detection-System/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── fraud_model.pkl
│   └── label_encoder.pkl
│
├── notebooks/
│   └── fraud_detection.ipynb
│
└── data/
    └── PS_20174392719_1491204439457_log.csv (not included)
```

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
