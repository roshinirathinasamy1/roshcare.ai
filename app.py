import streamlit as st
import pandas as pd
import pickle
from datetime import datetime

st.set_page_config(page_title="RoshCare AI", page_icon="💠", layout="wide")

if "users_db" not in st.session_state:
    st.session_state.users_db = {"rosh": {"password": "1234", "name": "Rosh"}}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = ""
if "history" not in st.session_state:
    st.session_state.history = []

if not st.session_state.logged_in:
    col1, col2, col3 = st.columns([1, 1.3, 1])
    with col2:
        st.title("💠 RoshCare AI")
        st.caption("Next-Gen Multi-Disease AI Diagnostics & Wellness Assistant")
        st.divider()
        tab_login, tab_signup = st.tabs(["🔐 Sign In", "📝 Create New Account"])

        with tab_login:
            u_in = st.text_input("Username", key="login_u", placeholder="Enter username")
            p_in = st.text_input("Password", type="password", key="login_p", placeholder="Enter password")
            if st.button("Login to RoshCare AI", type="primary", use_container_width=True):
                u_clean = u_in.strip().lower()
                if u_clean in st.session_state.users_db and st.session_state.users_db[u_clean]["password"] == p_in:
                    st.session_state.logged_in = True
                    st.session_state.current_user = st.session_state.users_db[u_clean]["name"]
                    st.rerun()
                else:
                    st.error("❌ Invalid Username or Password!")
            st.info("Demo Account -> Username: **rosh** | Password: **1234**")

        with tab_signup:
            new_name = st.text_input("Full Name", placeholder="e.g., Priya Kumar")
            new_user = st.text_input("Choose Username", placeholder="e.g., priya")
            new_pass = st.text_input("Create Password", type="password", placeholder="Min 4 characters")
            if st.button("Create Account & Enter", type="primary", use_container_width=True):
                u_reg = new_user.strip().lower()
                if not new_name.strip() or not u_reg or len(new_pass) < 4:
                    st.warning("⚠️ Fill all fields (Password min 4 chars).")
                elif u_reg in st.session_state.users_db:
                    st.error("⚠️ Username already exists!")
                else:
                    st.session_state.users_db[u_reg] = {"password": new_pass, "name": new_name.strip()}
                    st.session_state.logged_in = True
                    st.session_state.current_user = new_name.strip()
                    st.rerun()

else:
    diabetes_model = pickle.load(open("diabetes_model.sav", "rb"))
    heart_model = pickle.load(open("heart_model.sav", "rb"))
    cancer_model = pickle.load(open("cancer_model.sav", "rb"))

    st.sidebar.title("💠 RoshCare AI")
    st.sidebar.success(f"👋 Welcome, **{st.session_state.current_user}**!")
    st.sidebar.divider()
    menu = st.sidebar.radio(
        "🧭 AI Health Modules",
        [
            "🤖 AI Symptom Checker",
            "🩸 Diabetes Prediction",
            "❤️ Heart Disease Prediction",
            "🎗️ Breast Cancer Prediction",
            "📊 AI Health & BMI Score",
            "📋 Patient Test History"
        ]
    )
    st.sidebar.divider()
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.current_user = ""
        st.rerun()

    st.title("🏥 RoshCare AI — Intelligent Health Suite")
    st.divider()

    if menu == "🤖 AI Symptom Checker":
        st.subheader("🤖 Smart AI Symptom Triage")
        symptoms = st.multiselect(
            "Choose Symptoms:",
            [
                "Frequent Urination", "Excessive Thirst", "Unexplained Fatigue", "Blurred Vision",
                "Chest Pain / Tightness", "Shortness of Breath", "Dizziness", "Irregular Heartbeat",
                "High Fever", "Persistent Cough", "Body Ache", "Skin Lump / Swelling"
            ]
        )
        if st.button("🔍 Analyze Symptoms with AI", type="primary"):
            if not symptoms:
                st.warning("⚠️ Please select at least one symptom.")
            elif any(s in symptoms for s in ["Chest Pain / Tightness", "Shortness of Breath", "Irregular Heartbeat"]):
                st.error("🚨 **Urgent Cardiac Alert:** Consult a **Cardiologist** immediately.")
            elif any(s in symptoms for s in ["Frequent Urination", "Excessive Thirst", "Blurred Vision"]):
                st.warning("⚠️ **Metabolic Alert:** Consult an **Endocrinologist** for blood sugar testing.")
            elif "Skin Lump / Swelling" in symptoms:
                st.warning("⚠️ **Oncology Screening Alert:** Consult an **Oncologist** for evaluation.")
            else:
                st.success("✅ **General Viral / Fatigue Indication:** Rest well & consult a **General Physician**.")

    elif menu == "🩸 Diabetes Prediction":
        st.subheader("🩸 Diabetes AI Risk Prediction")
        p_name = st.text_input("Patient Name", value=st.session_state.current_user)
        c1, c2, c3 = st.columns(3)
        with c1:
            preg = st.number_input("Pregnancies", 0, 20, 1)
            skin = st.number_input("Skin Thickness", 0, 100, 20)
            dpf = st.number_input("Diabetes Pedigree", 0.0, 3.0, 0.50)
        with c2:
            gluc = st.number_input("Glucose Level", 0, 300, 110)
            ins = st.number_input("Insulin Level", 0, 900, 80)
            age = st.number_input("Age", 1, 120, 30)
        with c3:
            bp = st.number_input("Blood Pressure", 0, 200, 72)
            bmi = st.number_input("BMI Value", 0.0, 70.0, 24.5)

        if st.button("✨ Predict Diabetes Risk", type="primary"):
            df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
            pred = diabetes_model.predict(df)[0]
            prob = max(diabetes_model.predict_proba(df)[0]) * 100
            res = "High Risk (Diabetic)" if pred == 1 else "Low Risk (Normal)"
            st.metric("AI Confidence Score", f"{prob:.1f}%")
            if pred == 1:
                st.error(f"⚠️ **Result:** {res} — Consult an Endocrinologist.")
            else:
                st.success(f"✅ **Result:** {res} — Maintain a balanced diet.")
            st.session_state.history.append({"Time": datetime.now().strftime("%H:%M"), "Patient": p_name, "Test": "Diabetes", "Result": res})
            st.download_button("📥 Download Report", f"RoshCare AI\nPatient: {p_name}\nTest: Diabetes\nResult: {res}", file_name=f"{p_name}_Diabetes.txt")

    elif menu == "❤️ Heart Disease Prediction":
        st.subheader("❤️ Cardiac AI Risk Prediction")
        p_name = st.text_input("Patient Name", value=st.session_state.current_user)
        c1, c2, c3 = st.columns(3)
        with c1:
            age = st.number_input("Age", 1, 120, 45)
            bp = st.number_input("Resting BP", 50, 250, 120)
            hr = st.number_input("Max Heart Rate", 50, 250, 150)
        with c2:
            sex = st.selectbox("Gender", [1, 0], format_func=lambda x: "Male" if x == 1 else "Female")
            chol = st.number_input("Cholesterol", 100, 600, 200)
            exang = st.selectbox("Exercise Angina", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
        with c3:
            cp = st.selectbox("Chest Pain Type (0-3)", [0, 1, 2, 3])
            fbs = st.selectbox("Fasting Sugar > 120", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")

        if st.button("✨ Predict Heart Risk", type="primary"):
            df = pd.DataFrame([{"age": age, "sex": sex, "cp": cp, "trestbps": bp, "chol": chol, "fbs": fbs, "thalach": hr, "exang": exang}])
            pred = heart_model.predict(df)[0]
            prob = max(heart_model.predict_proba(df)[0]) * 100
            res = "High Risk (Cardiac)" if pred == 1 else "Low Risk (Healthy)"
            st.metric("AI Confidence Score", f"{prob:.1f}%")
            if pred == 1:
                st.error(f"⚠️ **Result:** {res} — Schedule an ECG with a Cardiologist.")
            else:
                st.success(f"✅ **Result:** {res} — Heart parameters look healthy.")
            st.session_state.history.append({"Time": datetime.now().strftime("%H:%M"), "Patient": p_name, "Test": "Heart Disease", "Result": res})
            st.download_button("📥 Download Report", f"RoshCare AI\nPatient: {p_name}\nTest: Heart\nResult: {res}", file_name=f"{p_name}_Heart.txt")

    elif menu == "🎗️ Breast Cancer Prediction":
        st.subheader("🎗️ Oncology Tumor AI Classification")
        p_name = st.text_input("Patient Name", value=st.session_state.current_user)
        c1, c2 = st.columns(2)
        with c1:
            rad = st.number_input("Mean Radius", 5.0, 35.0, 14.0)
            tex = st.number_input("Mean Texture", 5.0, 45.0, 19.0)
            per = st.number_input("Mean Perimeter", 40.0, 200.0, 90.0)
        with c2:
            area = st.number_input("Mean Area", 100.0, 2600.0, 600.0)
            smo = st.number_input("Mean Smoothness", 0.01, 0.30, 0.09)

        if st.button("✨ Predict Tumor Type", type="primary"):
            df = pd.DataFrame([{"mean radius": rad, "mean texture": tex, "mean perimeter": per, "mean area": area, "mean smoothness": smo}])
            pred = cancer_model.predict(df)[0]
            prob = max(cancer_model.predict_proba(df)[0]) * 100
            res = "Malignant (High Risk)" if pred == 0 else "Benign (Safe)"
            st.metric("AI Confidence Score", f"{prob:.1f}%")
            if pred == 0:
                st.error(f"⚠️ **Result:** {res} — Consult an Oncologist immediately.")
            else:
                st.success(f"✅ **Result:** {res} — Non-cancerous indicators.")
