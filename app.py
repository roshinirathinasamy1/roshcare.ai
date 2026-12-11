import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime

st.set_page_config(page_title="RoshCare AI | Clinical Diagnostics", page_icon="🏥", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #f4f7fa; }
.header-box { background: linear-gradient(90deg, #0a3d62 0%, #1e6091 100%); padding: 24px; border-radius: 12px; color: white; text-align: center; margin-bottom: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
.header-box h1 { color: white; margin: 0; font-size: 2.1rem; }
.header-box p { color: #d9e8f5; margin: 5px 0 0 0; font-size: 1rem; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def train_clinical_models():
    np.random.seed(42)
    n = 1000

    # 1. Diabetes Model (Realistic Clinical Thresholds)
    gluc = np.random.randint(60, 260, n)
    bmi = np.round(np.random.uniform(16.0, 48.0, n), 1)
    age_d = np.random.randint(18, 85, n)
    bp_d = np.random.randint(55, 140, n)
    ins = np.random.randint(10, 400, n)
    df_d = pd.DataFrame({"Glucose": gluc, "BloodPressure": bp_d, "Insulin": ins, "BMI": bmi, "Age": age_d})
    y_d = ((gluc >= 140) | ((gluc >= 126) & (bmi >= 28)) | ((bmi >= 34) & (age_d >= 45))).astype(int)
    m_diabetes = RandomForestClassifier(n_estimators=80, random_state=42).fit(df_d, y_d)

    # 2. Heart Disease Model
    age_h = np.random.randint(25, 85, n)
    sys_bp = np.random.randint(90, 210, n)
    chol = np.random.randint(120, 420, n)
    cp = np.random.randint(0, 4, n)
    max_hr = np.random.randint(70, 205, n)
    df_h = pd.DataFrame({"Age": age_h, "ChestPain": cp, "RestingBP": sys_bp, "Cholesterol": chol, "MaxHeartRate": max_hr})
    y_h = ((chol >= 240) | (sys_bp >= 145) | (cp >= 2) | ((age_h >= 60) & (max_hr < 105))).astype(int)
    m_heart = RandomForestClassifier(n_estimators=80, random_state=42).fit(df_h, y_h)

    # 3. Kidney Disease Model
    creat = np.round(np.random.uniform(0.5, 6.0, n), 2)
    urea = np.random.randint(10, 150, n)
    hemo = np.round(np.random.uniform(7.0, 17.5, n), 1)
    bp_k = np.random.randint(60, 180, n)
    df_k = pd.DataFrame({"Creatinine": creat, "BloodUrea": urea, "Hemoglobin": hemo, "BloodPressure": bp_k})
    y_k = ((creat >= 1.5) | (urea >= 50) | ((hemo < 10.5) & (bp_k >= 140))).astype(int)
    m_kidney = RandomForestClassifier(n_estimators=80, random_state=42).fit(df_k, y_k)

    # 4. Liver Disease Model
    bili = np.round(np.random.uniform(0.3, 8.0, n), 1)
    sgpt = np.random.randint(10, 250, n)
    sgot = np.random.randint(10, 250, n)
    alb = np.round(np.random.uniform(2.0, 5.5, n), 1)
    df_l = pd.DataFrame({"TotalBilirubin": bili, "SGPT_ALT": sgpt, "SGOT_AST": sgot, "Albumin": alb})
    y_l = ((bili >= 1.8) | (sgpt >= 56) | (sgot >= 48) | (alb < 3.2)).astype(int)
    m_liver = RandomForestClassifier(n_estimators=80, random_state=42).fit(df_l, y_l)

    return m_diabetes, m_heart, m_kidney, m_liver

STATE_CENTERS = {
    "Tamil Nadu": ("Directorate of Medical & Rural Health Services (TN)", "https://tn.gov.in", "104 / 108"),
    "Kerala": ("Directorate of Health Services (Kerala)", "https://kerala.gov.in", "1056 / 108"),
    "Karnataka": ("Department of Health & Family Welfare (Karnataka)", "https://karnataka.gov.in", "104 / 108"),
    "Andhra Pradesh": ("Commissioner of Health & Family Welfare (AP)", "https://ap.gov.in", "104 / 108"),
    "Telangana": ("Directorate of Public Health & Family Welfare (TS)", "https://telangana.gov.in", "104 / 108"),
    "Maharashtra": ("Public Health Department (Maharashtra)", "https://maharashtra.gov.in", "104 / 108"),
    "Delhi (NCT)": ("Directorate General of Health Services (Delhi)", "https://delhi.gov.in", "1031 / 102"),
    "National Portal (All India)": ("Ministry of Health & Family Welfare (eSanjeevani)", "https://mohfw.gov.in", "1075 / 112")
}

for k, v in [("users", {"rosh": "1234", "doctor": "med123"}), ("user", ""), ("records", [])]:
    if k not in st.session_state:
        st.session_state[k] = v
if not st.session_state.user:
    _, c2, _ = st.columns([1, 1.3, 1])
    with c2:
        st.markdown('<div class="header-box"><h1>🏥 RoshCare AI</h1><p>Clinical Multi-Disease Prediction & Healthcare Portal</p></div>', unsafe_allow_html=True)
        t1, t2 = st.tabs(["🔐 Clinician / Patient Login", "📝 Register New User"])
        with t1:
            u = st.text_input("Username", key="lu").strip().lower()
            p = st.text_input("Password", type="password", key="lp")
            if st.button("Sign In", type="primary", use_container_width=True):
                if u in st.session_state.users and st.session_state.users[u] == p:
                    st.session_state.user = u.capitalize()
                    st.rerun()
                else:
                    st.error("Invalid credentials. Demo: rosh / 1234")
            st.info("Demo Access -> Username: **rosh** | Password: **1234**")
        with t2:
            nu = st.text_input("Create Username").strip().lower()
            npw = st.text_input("Create Password", type="password")
            if st.button("Register & Access Portal", type="primary", use_container_width=True):
                if len(nu) >= 2 and len(npw) >= 4 and nu not in st.session_state.users:
                    st.session_state.users[nu] = npw
                    st.session_state.user = nu.capitalize()
                    st.rerun()
                else:
                    st.warning("Enter valid username and password (min 4 characters).")
else:
    m_diabetes, m_heart, m_kidney, m_liver = train_clinical_models()

    st.sidebar.markdown("## 🏥 RoshCare AI")
    st.sidebar.success(f"Logged in as: **{st.session_state.user}**")
    menu = st.sidebar.radio(
        "Navigation:",
        [
            "🩺 Multi-Disease Prediction Lab",
            "🇮🇳 State Govt Medical Centers",
            "🤖 Clinical Symptom Triage",
            "📋 Patient Diagnostic History"
        ]
    )
    st.sidebar.divider()
    st.sidebar.caption("Developed by Rosh | Clinical AI System")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.user = ""
        st.rerun()

    st.markdown('<div class="header-box"><h1>🏥 RoshCare AI — Multi-Disease Diagnostic System</h1><p>AI-Assisted Early Risk Screening & Public Healthcare Directory</p></div>', unsafe_allow_html=True)

    if menu == "🩺 Multi-Disease Prediction Lab":
        c_top1, c_top2 = st.columns(2)
        p_name = c_top1.text_input("Patient Full Name", value=st.session_state.user)
        disease = c_top2.selectbox(
            "Select Disease Screening Module:",
            ["Diabetes Mellitus", "Cardiovascular (Heart) Disease", "Chronic Kidney Disease", "Liver Function Disease"]
        )
        st.divider()

        if disease == "Diabetes Mellitus":
            st.subheader("🩸 Diabetes Risk Assessment")
            c1, c2 = st.columns(2)
            gluc = c1.number_input("Fasting / Random Glucose (mg/dL) [Normal: 70-125]", 40, 400, 105)
            bp = c1.number_input("Diastolic Blood Pressure (mm Hg) [Normal: 60-85]", 40, 180, 75)
            ins = c1.number_input("Insulin Level (mu U/ml) [Normal: 16-166]", 0, 600, 85)
            bmi = c2.number_input("Body Mass Index - BMI (kg/m²) [Normal: 18.5-24.9]", 10.0, 60.0, 23.5)
            age = c2.number_input("Patient Age (Years)", 1, 110, 35)

            if st.button("🔍 Run Diabetes Prediction", type="primary"):
                df = pd.DataFrame([{"Glucose": gluc, "BloodPressure": bp, "Insulin": ins, "BMI": bmi, "Age": age}])
                pred = m_diabetes.predict(df)[0]
                prob = m_diabetes.predict_proba(df)[0][1] * 100
                st.metric("AI Risk Probability", f"{prob:.1f}%")
                if pred == 1:
                    res = "HIGH RISK (Diabetic Indicators)"
                    st.error(f"⚠️ **Assessment:** {res} — Consult an Endocrinologist immediately.")
                else:
                    res = "LOW RISK (Normal Glucose Profile)"
                    st.success(f"✅ **Assessment:** {res} — Maintain healthy diet and physical activity.")
                st.session_state.records.append({"Time": datetime.now().strftime("%H:%M"), "Patient": p_name, "Disease": "Diabetes", "Risk %": f"{prob:.1f}%", "Result": res})
                st.download_button("📥 Download Clinical Report", f"ROSHCARE AI REPORT\nPatient: {p_name}\nScreening: Diabetes\nGlucose: {gluc} mg/dL | BMI: {bmi}\nRisk Score: {prob:.1f}%\nResult: {res}", f"{p_name}_Diabetes_Report.txt")

        elif disease == "Cardiovascular (Heart) Disease":
            st.subheader("❤️ Cardiovascular Risk Assessment")
            c1, c2 = st.columns(2)
            age = c1.number_input("Patient Age (Years)", 18, 110, 42)
            cp = c1.selectbox("Chest Pain Type", [0, 1, 2, 3], format_func=lambda x: ["0 - No Chest Pain", "1 - Mild Angina", "2 - Moderate / Non-Anginal", "3 - Severe Chest Pain"][x])
            sys_bp = c1.number_input("Resting Systolic BP (mm Hg) [Normal: 90-125]", 70, 240, 118)
            chol = c2.number_input("Serum Cholesterol (mg/dL) [Normal: <200]", 100, 500, 185)
            max_hr = c2.number_input("Maximum Heart Rate Achieved [Normal: 120-180]", 60, 220, 155)

            if st.button("🔍 Run Heart Disease Prediction", type="primary"):
                df = pd.DataFrame([{"Age": age, "ChestPain": cp, "RestingBP": sys_bp, "Cholesterol": chol, "MaxHeartRate": max_hr}])
                pred = m_heart.predict(df)[0]
                prob = m_heart.predict_proba(df)[0][1] * 100
                st.metric("AI Cardiac Risk Probability", f"{prob:.1f}%")
                if pred == 1:
                    res = "HIGH RISK (Cardiovascular Strain)"
                    st.error(f"⚠️ **Assessment:** {res} — Schedule an ECG & Cardiologist consultation.")
                else:
                    res = "LOW RISK (Healthy Cardiac Profile)"
                    st.success(f"✅ **Assessment:** {res} — Heart vitals are within normal limits.")
                st.session_state.records.append({"Time": datetime.now().strftime("%H:%M"), "Patient": p_name, "Disease": "Heart Disease", "Risk %": f"{prob:.1f}%", "Result": res})
                st.download_button("📥 Download Clinical Report", f"ROSHCARE AI REPORT\nPatient: {p_name}\nScreening: Heart Disease\nBP: {sys_bp} | Cholesterol: {chol}\nRisk Score: {prob:.1f}%\nResult: {res}", f"{p_name}_Heart_Report.txt")

        elif disease == "Chronic Kidney Disease":
            st.subheader("🧪 Renal (Kidney) Function Assessment")
            c1, c2 = st.columns(2)
            creat = c1.number_input("Serum Creatinine (mg/dL) [Normal: 0.6-1.2]", 0.2, 10.0, 0.9, format="%.2f")
            urea = c1.number_input("Blood Urea (mg/dL) [Normal: 15-40]", 5, 200, 28)
            hemo = c2.number_input("Hemoglobin (g/dL) [Normal: 12.0-16.5]", 4.0, 20.0, 13.8)
            bp_k = c2.number_input("Systolic Blood Pressure (mm Hg)", 70, 220, 118)

            if st.button("🔍 Run Kidney Disease Prediction", type="primary"):
                df = pd.DataFrame([{"Creatinine": creat, "BloodUrea": urea, "Hemoglobin": hemo, "BloodPressure": bp_k}])
                pred = m_kidney.predict(df)[0]
                prob = m_kidney.predict_proba(df)[0][1] * 100
                st.metric("AI Renal Risk Probability", f"{prob:.1f}%")
                if pred == 1:
                    res = "HIGH RISK (Renal Impairment Indicators)"
                    st.error(f"⚠️ **Assessment:** {res} — Consult a Nephrologist immediately.")
                else:
                    res = "LOW RISK (Normal Kidney Function)"
                    st.success(f"✅ **Assessment:** {res} — Renal parameters are normal.")
                st.session_state.records.append({"Time": datetime.now().strftime("%H:%M"), "Patient": p_name, "Disease": "Kidney Disease", "Risk %": f"{prob:.1f}%", "Result": res})
                st.download_button("📥 Download Clinical Report", f"ROSHCARE AI REPORT\nPatient: {p_name}\nScreening: Kidney Disease\nCreatinine: {creat} | Urea: {urea}\nRisk Score: {prob:.1f}%\nResult: {res}", f"{p_name}_Kidney_Report.txt")

        elif disease == "Liver Function Disease":
            st.subheader("🧬 Hepatic (Liver) Function Assessment")
            c1, c2 = st.columns(2)
            bili = c1.number_input("Total Bilirubin (mg/dL) [Normal: 0.3-1.2]", 0.1, 15.0, 0.8)
            sgpt = c1.number_input("SGPT / ALT Enzyme (U/L) [Normal: 7-55]", 5, 400, 32)
            sgot = c2.number_input("SGOT / AST Enzyme (U/L) [Normal: 8-48]", 5, 400, 28)
            alb = c2.number_input("Serum Albumin (g/dL) [Normal: 3.5-5.0]", 1.0, 6.5, 4.2)

            if st.button("🔍 Run Liver Disease Prediction", type="primary"):
                df = pd.DataFrame([{"TotalBilirubin": bili, "SGPT_ALT": sgpt, "SGOT_AST": sgot, "Albumin": alb}])
                pred = m_liver.predict(df)[0]
                prob = m_liver.predict_proba(df)[0][1] * 100
                st.metric("AI Hepatic Risk Probability", f"{prob:.1f}%")
                if pred == 1:
                    res = "HIGH RISK (Elevated Liver Enzymes)"
                    st.error(f"⚠️ **Assessment:** {res} — Consult a Hepatologist / Gastroenterologist.")
                else:
                    res = "LOW RISK (Normal Liver Profile)"
                    st.success(f"✅ **Assessment:** {res} — Liver enzymes are within healthy range.")
                st.session_state.records.append({"Time": datetime.now().strftime("%H:%M"), "Patient": p_name, "Disease": "Liver Disease", "Risk %": f"{prob:.1f}%", "Result": res})
                st.download_button("📥 Download Clinical Report", f"ROSHCARE AI REPORT\nPatient: {p_name}\nScreening: Liver Disease\nBilirubin: {bili} | SGPT: {sgpt}\nRisk Score: {prob:.1f}%\nResult: {res}", f"{p_name}_Liver_Report.txt")

    elif menu == "🇮🇳 State Govt Medical Centers":
        st.subheader("🇮🇳 State-Wise Government Medical Centers & Telemedicine Portals")
        state = st.selectbox("Select State / Union Territory:", list(STATE_CENTERS.keys()))
        dept, url, helpline = STATE_CENTERS[state]
        st.info(f"🏛️ **Official Health Authority:** {dept}")
        st.warning(f"📞 **Emergency & Medical Helpline:** {helpline}")
        st.link_button(f"🌐 Open {state} Official Health Portal", url, type="primary")
        st.divider()
        st.subheader("🔗 National Healthcare & Diagnostic Portals")
        c1, c2, c3 = st.columns(3)
        c1.link_button("🩺 eSanjeevani Free Govt OPD", "https://mohfw.gov.in", use_container_width=True)
        c2.link_button("💳 Ayushman Bharat (ABHA)", "https://abdm.gov.in", use_container_width=True)
        c3.link_button("🏥 AIIMS New Delhi Portal", "https://aiims.edu", use_container_width=True)

    elif menu == "🤖 Clinical Symptom Triage":
        st.subheader("🤖 Multi-Disease Symptom Triage")
        sym = st.multiselect("Select Observed Clinical Symptoms:", ["Frequent Urination", "Excessive Thirst", "Chest Pain", "Shortness of Breath", "Swelling in Legs/Ankles", "Yellowing of Eyes (Jaundice)", "Dark Urine", "High Fever"])
        if st.button("🔍 Evaluate Symptoms", type="primary"):
            if not sym:
                st.warning("Please select at least one symptom.")
            elif "Chest Pain" in sym or "Shortness of Breath" in sym:
                st.error("🚨 **Cardiac Alert:** Recommend immediate ECG & **Cardiologist** consultation.")
            elif "Yellowing of Eyes (Jaundice)" in sym or "Dark Urine" in sym:
                st.error("🚨 **Hepatic Alert:** Recommend Liver Function Test (LFT) & **Hepatologist** consultation.")
            elif "Swelling in Legs/Ankles" in sym:
                st.warning("⚠️ **Renal Alert:** Recommend Serum Creatinine test & **Nephrologist** consultation.")
            elif "Frequent Urination" in sym or "Excessive Thirst" in sym:
                st.warning("⚠️ **Metabolic Alert:** Recommend Fasting Blood Sugar test & **Endocrinologist** consultation.")
            else:
                st.success("✅ **General Observation:** Consult a **General Physician** for routine evaluation.")

    elif menu == "📋 Patient Diagnostic History":
        st.subheader("📋 Session Clinical Screening Log")
        if st.session_state.records:
            st.dataframe(pd.DataFrame(st.session_state.records), use_container_width=True)
        else:
            st.info("No screenings recorded in this session yet.")
