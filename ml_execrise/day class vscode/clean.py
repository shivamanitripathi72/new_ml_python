import streamlit as st
import pandas as pd
import joblib

# Page config
st.set_page_config(page_title="Loan Approval Predictor", page_icon="🏦", layout="centered")

st.title("🏦 Loan Approval Prediction App")
st.write("Applicant ki details enter karein aur check karein ki loan approve hoga ya nahi.")

# Model load karein
@st.cache_resource
def load_model():
    return joblib.load("/home/shiva-mani-tripathi/Documents/ml_execrise/day class vscode/loan_model.pkl")

model = load_model()

# Input form
with st.form("loan_form"):
    col1, col2 = st.columns(2)

    with col1:
        person_age = st.number_input("Age (Umra)", min_value=18, max_value=100, value=25)
        person_gender = st.selectbox("Gender", ["female", "male"])
        person_education = st.selectbox(
            "Education",
            ["Associate", "Bachelor", "Doctorate", "High School", "Master"]
        )
        person_income = st.number_input("Annual Income ($)", min_value=0.0, value=50000.0, step=1000.0)
        person_emp_exp = st.number_input("Employment Experience (Years)", min_value=0, max_value=60, value=2)
        person_home_ownership = st.selectbox(
            "Home Ownership",
            ["MORTGAGE", "OTHER", "OWN", "RENT"]
        )

    with col2:
        loan_amnt = st.number_input("Loan Amount ($)", min_value=500.0, value=10000.0, step=500.0)
        loan_intent = st.selectbox(
            "Loan Intent",
            ["DEBTCONSOLIDATION", "EDUCATION", "HOMEIMPROVEMENT", "MEDICAL", "PERSONAL", "VENTURE"]
        )
        loan_int_rate = st.number_input("Interest Rate (%)", min_value=0.0, max_value=40.0, value=11.0, step=0.1)
        cb_person_cred_hist_length = st.number_input("Credit History Length (Years)", min_value=0.0, max_value=50.0, value=3.0)
        credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=650)
        previous_loan_defaults_on_file = st.selectbox("Previous Loan Defaults on File?", ["No", "Yes"])

    submitted = st.form_submit_button("Predict Loan Status")

if submitted:
    # loan_percent_income automatic calculate hoga
    loan_percent_income = round(loan_amnt / person_income, 2) if person_income > 0 else 0.0

    # DataFrame banayein (exact training column names ke saath)
    input_data = pd.DataFrame([{
        "person_age": float(person_age),
        "person_gender": person_gender,
        "person_education": person_education,
        "person_income": float(person_income),
        "person_emp_exp": int(person_emp_exp),
        "person_home_ownership": person_home_ownership,
        "loan_amnt": float(loan_amnt),
        "loan_intent": loan_intent,
        "loan_int_rate": float(loan_int_rate),
        "loan_percent_income": float(loan_percent_income),
        "cb_person_cred_hist_length": float(cb_person_cred_hist_length),
        "credit_score": int(credit_score),
        "previous_loan_defaults_on_file": previous_loan_defaults_on_file
    }])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Result:")
    if prediction == 1:
        st.success(f"✅ Loan Approved! (Approval Probability: {probability * 100:.2f}%)")
    else:
        st.error(f"❌ Loan Rejected. (Approval Probability: {probability * 100:.2f}%)")

    st.info(f"Calculated Loan-to-Income Ratio: **{loan_percent_income:.2f}**")s