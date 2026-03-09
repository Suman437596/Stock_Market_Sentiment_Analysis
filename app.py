import streamlit as st
import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("model_rf.pkl", "rb"))

st.title("📈 Trade Profit/Loss Prediction")

st.write("Enter trade details to predict if trade will be Profit or Loss")


# User Inputs
size_usd = st.number_input("Size USD", min_value=0.0)
execution_price = st.number_input("Execution Price", min_value=0.0)

side = st.selectbox("Side", ["BUY", "SELL"])
classification = st.selectbox(
    "Market Sentiment",
    ["Extreme Greed", "Greed", "Neutral", "Fear"]
)

# Create dataframe
input_data = pd.DataFrame({
    "Size USD": [size_usd],
    "Execution Price": [execution_price],
    "Side": [side],
    "classification": [classification]
})

# Convert categorical → dummy
input_data = pd.get_dummies(input_data, drop_first=True)

# Match training columns
input_data = input_data.reindex(columns=model.feature_names_in_, fill_value=0)

# Prediction
if st.button("Predict Result"):

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)

    if prediction == 1:
        st.success("✅ Trade likely PROFIT")
    else:
        st.error("⚠️ Trade likely LOSS")

    st.write("Prediction Probability:")
    st.write(probability)