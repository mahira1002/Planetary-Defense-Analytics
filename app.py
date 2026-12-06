
import streamlit as st
import pandas as pd
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

pha_model = joblib.load(
    os.path.join(BASE_DIR, "models", "pha_classification_model.pkl")
)

diameter_model = joblib.load(
    os.path.join(BASE_DIR, "models", "diameter_regression_model.pkl")
)

st.set_page_config(
    page_title="Planetary Defense Analytics",
    page_icon="🌌",
    layout="wide"
)

st.title("Planetary Defense Analytics")
st.write("Asteroid Classification and Diameter Prediction")

st.divider()

pha_features = [
    "epoch", "epoch_mjd", "epoch_cal", "e", "a", "i",
    "ad", "n", "tp", "tp_cal", "per", "per_y", "rms",
    "om_sin", "om_cos", "w_sin", "w_cos", "ma_sin", "ma_cos"
]

diameter_features = [
    "H", "albedo", "epoch", "epoch_mjd", "epoch_cal",
    "e", "a", "q", "i", "ad", "n", "tp", "tp_cal",
    "per", "per_y", "moid_ld", "rms",
    "om_sin", "om_cos", "w_sin", "w_cos", "ma_sin", "ma_cos"
]

def create_inputs(features, prefix):
    values = {}
    for feature in features:
        values[feature] = st.number_input(
            feature,
            value=0.0,
            format="%.6f",
            key=f"{prefix}_{feature}"
        )
    return pd.DataFrame([values], columns=features)

tab1, tab2 = st.tabs(["PHA Classification", "Diameter Prediction"])

with tab1:
    st.header("PHA Classification")
    pha_input = create_inputs(pha_features, "pha")

    if st.button("Predict PHA"):
        prediction = pha_model.predict(pha_input)[0]
        probability = pha_model.predict_proba(pha_input)[0][1]

        st.write(f"PHA Probability: {probability * 100:.2f}%")

        if prediction == 1:
            st.error("Potentially Hazardous Asteroid")
        else:
            st.success("Non-PHA Asteroid")

with tab2:
    st.header("Diameter Prediction")
    diameter_input = create_inputs(diameter_features, "diameter")

    if st.button("Predict Diameter"):
        prediction = diameter_model.predict(diameter_input)[0]
        st.success(f"Predicted Diameter: {prediction:.4f} km")
