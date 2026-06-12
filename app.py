import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("models/fraud_model.pkl")

st.title("Fraud Detection System")

st.write("Enter transaction details below")

# Transaction Type
transaction_type = st.selectbox(
    "Transaction Type",
    ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
)

# Manual mapping
type_mapping = {
    "CASH_IN": 0,
    "CASH_OUT": 1,
    "DEBIT": 2,
    "PAYMENT": 3,
    "TRANSFER": 4
}

amount = st.number_input(
    "Transaction Amount",
    min_value=0.0
)

oldbalanceOrg = st.number_input(
    "Sender Balance Before Transaction",
    min_value=0.0
)

newbalanceOrig = st.number_input(
    "Sender Balance After Transaction",
    min_value=0.0
)

oldbalanceDest = st.number_input(
    "Receiver Balance Before Transaction",
    min_value=0.0
)

newbalanceDest = st.number_input(
    "Receiver Balance After Transaction",
    min_value=0.0
)

step = st.number_input(
    "Transaction Step",
    min_value=1,
    value=1
)

if st.button("Predict Fraud"):

    encoded_type = type_mapping[transaction_type]

    input_data = pd.DataFrame([{
        "step": step,
        "type": encoded_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error(
            f"🚨 Fraud Detected\n\nFraud Probability: {probability:.2%}"
        )
    else:
        st.success(
            f"✅ Legitimate Transaction\n\nFraud Probability: {probability:.2%}"
        )