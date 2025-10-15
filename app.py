import streamlit as st
import joblib
import numpy as np

st.title("🔠 Prediksi Aksara Jawa (Real-time)")

# Load model
model = joblib.load('model_knn.joblib')
scaler = joblib.load('scaler.joblib')
imputer = joblib.load('imputer.joblib')

# Input 16 fitur
st.subheader("Masukkan 16 Nilai Fitur (Z1 - Z16)")
features = []
for i in range(16):
    val = st.number_input(f"Z{i+1}", value=0.0)
    features.append(val)

if st.button("Prediksi Huruf"):
    features_array = np.array([features])
    features_imputed = imputer.transform(features_array)
    features_scaled = scaler.transform(features_imputed)
    prediction = model.predict(features_scaled)
    st.success(f"Hasil Prediksi: **{prediction[0]}**")
