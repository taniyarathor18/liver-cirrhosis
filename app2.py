import streamlit as st
import pandas as pd
import joblib


model = joblib.load("liver_cirrhosis_model.pkl")

st.title("🩺 Liver Cirrhosis Stage Prediction")
st.write("Enter patient details to predict the stage of liver cirrhosis")


age = st.number_input("Age", min_value=1, max_value=120, step=1)
sex = st.selectbox("Sex", ["Male", "Female"])
bilirubin = st.number_input("Bilirubin (mg/dL)", min_value=0.0, step=0.1)
alk_phosphate = st.number_input("Alkaline Phosphate (U/L)", min_value=0.0, step=0.1)
sgot = st.number_input("SGOT (U/L)", min_value=0.0, step=0.1)
albumin = st.number_input("Albumin (g/dL)", min_value=0.0, step=0.1)
protime = st.number_input("Prothrombin Time (seconds)", min_value=0.0, step=0.1)
ascites = st.selectbox("Ascites", ["Yes", "No"])
hepatomegaly = st.selectbox("Hepatomegaly", ["Yes", "No"])
spiders = st.selectbox("Spiders", ["Yes", "No"])
edema = st.selectbox("Edema", ["Yes", "No"])
alcohol = st.selectbox("Alcohol Consumption", ["Yes", "No"])


sex_val = 1 if sex == "Male" else 0
ascites_val = 1 if ascites == "Yes" else 0
hepatomegaly_val = 1 if hepatomegaly == "Yes" else 0
spiders_val = 1 if spiders == "Yes" else 0
edema_val = 1 if edema == "Yes" else 0
alcohol_val = 1 if alcohol == "Yes" else 0


if st.button("🔍 Predict"):
    
    input_data = pd.DataFrame([[
        age, sex_val, bilirubin, alk_phosphate, sgot,
        albumin, protime, ascites_val, hepatomegaly_val,
        spiders_val, edema_val, alcohol_val
    ]], columns=[
        "Age", "Sex", "Bilirubin", "Alk_Phosphate", "SGOT",
        "Albumin", "Protime", "Ascites", "Hepatomegaly",
        "Spiders", "Edema", "Alcohol"
    ])

    prediction = model.predict(input_data)[0]
    st.success(f"Predicted Liver Cirrhosis Stage: {prediction}")
