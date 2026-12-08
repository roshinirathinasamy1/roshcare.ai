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
    c1, c2, c3 = st.columns([1, 1.3, 1])
    with c2:
        st.title("💠 RoshCare AI")
        st.caption("Multi-Disease AI Diagnostics & Wellness Assistant")
        st.divider()
        t1, t2 = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t1:
            u = st.text_input("Username", key="lu")
            p = st.text_input("Password", type="password", key="lp")
            if st.button("Login", type="primary", use_container_width=True):
                uc = u.strip().lower()
                if uc in st.session_state.users_db and st.session_state.users_db[uc]["password"] == p:
                    st.session_state.logged_in = True
                    st.session_state.current_user = st.session_state.users_db[uc]["name"]
                    st.rerun()
                else:
                    st.error("❌ Invalid! Demo: rosh / 1234")
        with t2:
            nn = st.text_input("Full Name")
            nu = st.text_input("Choose Username")
            npw = st.text_input("Create Password", type="password")
            if st.button("Create Account", type="primary", use_container_width=True):
                ur = nu.strip().lower()
                if not nn.strip() or not ur or len(npw) < 4:
                    st.warning("⚠️ Fill all fields (Min 4 char password).")
                elif ur in st.session_state.users_db:
                    st.error("⚠️ Username taken!")
                else:
                    st.session_state.users_db[ur] = {"password": npw, "name": nn.strip()}
                    st.session_state.logged_in = True
                    st.session_state.current_user = nn.strip()
                    st.rerun()
else:
    d_mod = pickle.load(open("diabetes_model.sav", "rb"))
    h_mod = pickle.load(open("heart_model.sav", "rb"))
    c_mod = pickle.load(open("cancer_model.sav", "rb"))

    st.sidebar.title("💠 RoshCare AI")
    st.sidebar.success(f"👋 Welcome, **{st.session_state.current_user}**!")
    menu = st.sidebar.radio("🧭 Modules", ["🤖 AI Symptom Checker", "🩸 Diabetes Prediction", "❤️ Heart Disease Prediction", "🎗️ Breast Cancer Prediction", "📊 AI Health & BMI Score", "📋 Patient Test History"])
    st.sidebar.divider()
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🏥 RoshCare AI — Intelligent Health Suite")
    st.divider()

    if menu == "🤖 AI Symptom Checker":
        st.subheader("🤖 Smart AI Symptom Triage")
        sym = st.multiselect("Select Symptoms:", ["Frequent Urination", "Excessive Thirst", "Blurred Vision", "Chest Pain", "Shortness of Breath", "Irregular Heartbeat", "High Fever", "Cough", "Skin Lump"])
        if st.button("🔍 Analyze Symptoms", type="primary"):
            if not sym:
                st.warning("⚠️ Select at least one symptom.")
            elif any(s in sym for s in ["Chest Pain", "Shortness of Breath", "Irregular Heartbeat"]):
                st.error("🚨 Cardiac Alert: Consult a **Cardiologist** immediately.")
            elif any(s in sym for s in ["Frequent Urination", "Excessive Thirst", "Blurred Vision"]):
                st.warning("⚠️ Metabolic Alert: Consult an **Endocrinologist**.")
            elif "Skin Lump" in sym:
                st.warning("⚠️ Oncology Alert: Consult an **Oncologist**.")
            else:
                st.success("✅ General Viral Indication: Rest well & consult a **Physician**.")

    elif menu == "🩸 Diabetes Prediction":
        st.subheader("🩸 Diabetes AI Prediction")
        pn = st.text_input("Patient Name", value=st.session_state.current_user)
        c1, c2, c3 = st.columns(3)
        preg = c1.number_input("Pregnancies", 0, 20, 1)
        skin = c1.number_input("Skin Thickness", 0, 100, 20)
        dpf = c1.number_input("Pedigree Function", 0.0, 3.0, 0.50)
        gluc = c2.number_input("Glucose", 0, 300, 110)
        ins = c2.number_input("Insulin", 0, 900, 80)
        age = c2.number_input("Age", 1, 120, 30)
        bp = c3.number_input("Blood Pressure", 0, 200, 72)
        bmi = c3.number_input("BMI", 0.0, 70.0, 24.5)
        if st.button("✨ Predict Diabetes", type="primary"):
            df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
            pred = d_mod.predict(df)[0]
            prob = max(d_mod.predict_proba(df)[0]) * 100
            res = "High Risk (Diabetic)" if pred == 1 else "Low Risk (Normal)"
            st.metric("AI Confidence", f"{prob:.1f}%")
            st.error(f"⚠️ {res}") if pred == 1 else st.success(f"✅ {res}")
            st.session_state.history.append({"Time": datetime.now().strftime("%H:%M"), "Patient": pn, "Test": "Diabetes", "Result": res})
            st.download_button("📥 Download Report", f"RoshCare AI\nPatient: {pn}\nTest: Diabetes\nResult: {res}", f"{pn}_Diabetes.txt")

    elif menu == "❤️ Heart Disease Prediction":
        st.subheader("❤️ Cardiac AI Prediction")
        pn = st.text_input("Patient Name", value=st.session_state.current_user)
        c1, c2, c3 = st.columns(3)
        age = c1.number_input("Age", 1, 120, 45)
        bp = c1.number_input("Resting BP", 50, 250, 120)
        hr = c1.number_input("Max Heart Rate", 50, 250, 150)
        sex = c2.selectbox("Gender", [1, 0], format_func=lambda x: "Male" if x == 1 else "Female")
        chol = c2.number_input("Cholesterol", 100, 600, 200)
        exang = c2.selectbox("Exercise Angina", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
        cp = c3.selectbox("Chest Pain (0-3)", [0, 1, 2, 3])
        fbs = c3.selectbox("Fasting Sugar > 120", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
        if st.button("✨ Predict Heart Risk", type="primary"):
            df = pd.DataFrame([{"age": age, "sex": sex, "cp": cp, "trestbps": bp, "chol": chol, "fbs": fbs, "thalach": hr, "exang": exang}])
            pred = h_mod.predict(df)[0]
            prob = max(h_mod.predict_proba(df)[0]) * 100
            res = "High Risk (Cardiac)" if pred == 1 else "Low Risk (Healthy)"
            st.metric("AI Confidence", f"{prob:.1f}%")
            st.error(f"⚠️ {res}") if pred == 1 else st.success(f"✅ {res}")
            st.session_state.history.append({"Time": datetime.now().strftime("%H:%M"), "Patient": pn, "Test": "Heart", "Result": res})
            st.download_button("📥 Download Report", f"RoshCare AI\nPatient: {pn}\nTest: Heart\nResult: {res}", f"{pn}_Heart.txt")

    elif menu == "🎗️ Breast Cancer Prediction":
        st.subheader("🎗️ Oncology Tumor Classification")
        pn = st.text_input("Patient Name", value=st.session_state.current_user)
        c1, c2 = st.columns(2)
        rad = c1.number_input("Mean Radius", 5.0, 35.0, 14.0)
        tex = c1.number_input("Mean Texture", 5.0, 45.0, 19.0)
        per = c1.number_input("Mean Perimeter", 40.0, 200.0, 90.0)
        area = c2.number_input("Mean Area", 100.0, 2600.0, 600.0)
        smo = c2.number_input("Mean Smoothness", 0.01, 0.30, 0.09)
        if st.button("✨ Predict Tumor", type="primary"):
            df = pd.DataFrame([{"mean radius": rad, "mean texture": tex, "mean perimeter": per, "mean area": area, "mean smoothness": smo}])
            pred = c_mod.predict(df)[0]
            prob = max(c_mod.predict_proba(df)[0]) * 100
            res = "Malignant (High Risk)" if pred == 0 else "Benign (Safe)"
            st.metric("AI Confidence", f"{prob:.1f}%")
            st.error(f"⚠️ {res}") if pred == 0 else st.success(f"✅ {res}")
            st.session_state.history.append({"Time": datetime.now().strftime("%H:%M"), "Patient": pn, "Test": "Oncology", "Result": res})
            st.download_button("📥 Download Report", f"RoshCare AI\nPatient: {pn}\nTest: Oncology\nResult: {res}", f"{pn}_Oncology.txt")

    elif menu == "📊 AI Health & BMI Score":
        st.subheader("📊 AI Lifestyle & Wellness Analyzer")
        c1, c2 = st.columns(2)
        h = c1.number_input("Height (cm)", 100, 230, 165)
        w = c1.number_input("Weight (kg)", 30, 200, 62)
        sl = c2.slider("Daily Sleep (Hours)", 3, 12, 7)
        wa = c2.slider("Water Intake (Glasses)", 1, 15, 8)
        if st.button("⚡ Calculate AI Wellness Score", type="primary"):
            bmi = w / ((h / 100) ** 2)
            sc = 60 + (20 if 18.5 <= bmi <= 24.9 else 0) + (10 if sl >= 7 else 0) + (10 if wa >= 7 else 0)
            ca, cb = st.columns(2)
            ca.metric("Your BMI", f"{bmi:.1f} kg/m²")
            cb.metric("AI Wellness Score", f"{sc} / 100")
            st.success("🌟 Excellent Health!") if sc >= 85 else st.info("👍 Good Health! Keep improving.")

    elif menu == "📋 Patient Test History":
        st.subheader("📋 Session Diagnostic History")
        if st.session_state.history:
            st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)
        else:
            st.info("No tests run yet in this session. Run a prediction first!")
