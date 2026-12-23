import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")

st.title("Liver Disease Prediction App")
st.caption("Educational demonstration only — not a medical diagnosis.")

age = st.number_input("Age", min_value=1, max_value=120, value=45)
gender = st.selectbox("Gender", ["Female", "Male"])
tb = st.number_input("Total Bilirubin", min_value=0.0, value=1.0)
db = st.number_input("Direct Bilirubin", min_value=0.0, value=0.3)
alp = st.number_input("Alkaline Phosphotase", min_value=0.0, value=200.0)
alt = st.number_input("Alamine Aminotransferase", min_value=0.0, value=30.0)
ast = st.number_input("Aspartate Aminotransferase", min_value=0.0, value=35.0)
tp = st.number_input("Total Proteins", min_value=0.0, value=6.5)
albumin = st.number_input("Albumin", min_value=0.0, value=3.5)
ratio = st.number_input("Albumin and Globulin Ratio", min_value=0.0, value=1.0)

if st.button("Predict"):
    features = pd.DataFrame([[age, int(gender == "Male"), tb, db, alp, alt, ast, tp, albumin, ratio]], columns=model.feature_names_in_)
    prediction = model.predict(features)
    st.write("Prediction:", "Liver disease class" if prediction[0] == 1 else "No liver disease class")
