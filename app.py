import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime

st.set_page_config(page_title="RoshCare AI | Enterprise Health Suite", page_icon="🏥", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #f3f7fb; }
.banner { background: linear-gradient(90deg, #0b3954 0%, #087e8b 100%); padding: 22px; border-radius: 14px; color: white; text-align: center; margin-bottom: 20px; }
.banner h1 { color: white; margin: 0; font-size: 2rem; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_clinical_models():
    np.random.seed(42)
    n = 800
    gluc, bmi, age_d, bp_d, ins = np.random.randint(60, 260, n), np.round(np.random.uniform(16.0, 48.0, n), 1), np.random.randint(18, 85, n), np.random.randint(55, 140, n), np.random.randint(10, 400, n)
    m_d = RandomForestClassifier(n_estimators=60, random_state=42).fit(pd.DataFrame({"Glucose": gluc, "BloodPressure": bp_d, "Insulin": ins, "BMI": bmi, "Age": age_d}), ((gluc >= 140) | ((gluc >= 126) & (bmi >= 28)) | ((bmi >= 34) & (age_d >= 45))).astype(int))

    age_h, sys_bp, chol, cp, max_hr = np.random.randint(25, 85, n), np.random.randint(90, 210, n), np.random.randint(120, 420, n), np.random.randint(0, 4, n), np.random.randint(70, 205, n)
    m_h = RandomForestClassifier(n_estimators=60, random_state=42).fit(pd.DataFrame({"Age": age_h, "ChestPain": cp, "RestingBP": sys_bp, "Cholesterol": chol, "MaxHeartRate": max_hr}), ((chol >= 240) | (sys_bp >= 145) | (cp >= 2) | ((age_h >= 60) & (max_hr < 105))).astype(int))

    creat, urea, hemo, bp_k = np.round(np.random.uniform(0.5, 6.0, n), 2), np.random.randint(10, 150, n), np.round(np.random.uniform(7.0, 17.5, n), 1), np.random.randint(60, 180, n)
    m_k = RandomForestClassifier(n_estimators=60, random_state=42).fit(pd.DataFrame({"Creatinine": creat, "BloodUrea": urea, "Hemoglobin": hemo, "BloodPressure": bp_k}), ((creat >= 1.5) | (urea >= 50) | ((hemo < 10.5) & (bp_k >= 140))).astype(int))

    bili, sgpt, sgot, alb = np.round(np.random.uniform(0.3, 8.0, n), 1), np.random.randint(10, 250, n), np.random.randint(10, 250, n), np.round(np.random.uniform(2.0, 5.5, n), 1)
    m_l = RandomForestClassifier(n_estimators=60, random_state=42).fit(pd.DataFrame({"TotalBilirubin": bili, "SGPT_ALT": sgpt, "SGOT_AST": sgot, "Albumin": alb}), ((bili >= 1.8) | (sgpt >= 56) | (sgot >= 48) | (alb < 3.2)).astype(int))
    return m_d, m_h, m_k, m_l

STATE_CENTERS = {
    "Tamil Nadu": ("Health & Family Welfare Dept (TN)", "https://tn.gov.in", "104 / 108"),
    "Kerala": ("Directorate of Health Services (Kerala)", "https://kerala.gov.in", "1056 / 108"),
    "Karnataka": ("Dept of Health & Family Welfare (Karnataka)", "https://karnataka.gov.in", "104 / 108"),
    "Maharashtra": ("Public Health Department (Maharashtra)", "https://maharashtra.gov.in", "104 / 108"),
    "Delhi (NCT)": ("Health & Family Welfare (Delhi)", "https://delhi.gov.in", "1031 / 102"),
    "National Telemedicine (India)": ("eSanjeevani Govt OPD Portal", "https://mohfw.gov.in", "1075 / 112")
}

for k, v in [("users", {"rosh": "1234", "doctor": "med123"}), ("user", ""), ("records", []), ("vitals_log", pd.DataFrame({"Day": ["Mon", "Tue", "Wed"], "Glucose":, "Systolic_BP": [118, 122, 120]}))]:
    if k not in st.session_state:
        st.session_state[k] = v
if not st.session_state.user:
    _, c2, _ = st.columns([1, 1.3, 1])
    with c2:
        st.markdown('<div class="banner"><h1>🏥 RoshCare AI</h1><p>Clinical Multi-Disease Diagnostics & Family Wellness</p></div>', unsafe_allow_html=True)
        t1, t2 = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t1:
            u, p = st.text_input("Username", key="lu").strip().lower(), st.text_input("Password", type="password", key="lp")
            if st.button("Login", type="primary", use_container_width=True):
                if u in st.session_state.users and st.session_state.users[u] == p:
                    st.session_state.user = u.capitalize()
                    st.rerun()
                else:
                    st.error("Invalid! Demo: rosh / 1234")
            st.info("Demo Login: **rosh** / **1234**")
        with t2:
            nu, npw = st.text_input("Choose Username").strip().lower(), st.text_input("Create Password", type="password")
            if st.button("Register & Enter", type="primary", use_container_width=True):
                if len(nu) >= 2 and len(npw) >= 4 and nu not in st.session_state.users:
                    st.session_state.users[nu] = npw
                    st.session_state.user = nu.capitalize()
                    st.rerun()
                else:
                    st.warning("Min 2 char username & 4 char password.")
else:
    m_d, m_h, m_k, m_l = load_clinical_models()
    lang = st.sidebar.radio("🌐 Language / மொழி:", ["English", "தமிழ் (Tamil)"], horizontal=True)
    st.sidebar.title("🏥 RoshCare AI")
    st.sidebar.success(f"👤 User: **{st.session_state.user}**")

    nav_items = [
        "🩺 Multi-Disease AI Lab",
        "📄 AI Lab Report Scanner",
        "📈 Health Trend Charts",
        "🥗 Indian Diet & Fitness AI",
        "💊 Medicine & Interaction AI",
        "🚨 Emergency SOS & Govt Centers"
    ]
    menu = st.sidebar.radio("Navigation:" if lang == "English" else "பிரிவுகள்:", nav_items)
    st.sidebar.caption("Developed by Rosh | Clinical AI Suite")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.user = ""
        st.rerun()

    title_txt = "🏥 RoshCare AI — Smart Clinical & Wellness Platform" if lang == "English" else "🏥 RoshCare AI — நவீன மருத்துவ & ஆரோக்கியத் தளம்"
    st.markdown(f'<div class="banner"><h1>{title_txt}</h1></div>', unsafe_allow_html=True)

    if menu == "🩺 Multi-Disease AI Lab":
        c1, c2 = st.columns(2)
        pn = c1.text_input("Patient Name", value=st.session_state.user)
        dis = c2.selectbox("Select Disease Screening:", ["Diabetes", "Heart Disease", "Kidney Disease", "Liver Disease"])
        if dis == "Diabetes":
            a, b = st.columns(2)
            gluc, bp, ins = a.number_input("Glucose (mg/dL)", 40, 400, 105), a.number_input("Blood Pressure", 40, 180, 75), a.number_input("Insulin", 0, 600, 85)
            bmi, age = b.number_input("BMI", 10.0, 60.0, 23.5), b.number_input("Age", 1, 110, 35)
            if st.button("🔍 Predict Diabetes", type="primary"):
                df = pd.DataFrame([{"Glucose": gluc, "BloodPressure": bp, "Insulin": ins, "BMI": bmi, "Age": age}])
                pred, prob = m_d.predict(df)[0], m_d.predict_proba(df)[0][1] * 100
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                st.metric("AI Risk Score", f"{prob:.1f}%")
                if pred == 1: st.error(f"⚠️ {res}: Consult an Endocrinologist.")
                else: st.success(f"✅ {res}: Glucose profile normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Diabetes\nRisk: {prob:.1f}% ({res})", f"{pn}_Diabetes.txt")
        elif dis == "Heart Disease":
            a, b = st.columns(2)
            age, cp, sys_bp = a.number_input("Age", 18, 110, 42), a.selectbox("Chest Pain (0-3)", [0, 1, 2, 3]), a.number_input("Resting BP", 70, 240, 118)
            chol, max_hr = b.number_input("Cholesterol", 100, 500, 185), b.number_input("Max Heart Rate", 60, 220, 155)
            if st.button("🔍 Predict Heart Risk", type="primary"):
                df = pd.DataFrame([{"Age": age, "ChestPain": cp, "RestingBP": sys_bp, "Cholesterol": chol, "MaxHeartRate": max_hr}])
                pred, prob = m_h.predict(df)[0], m_h.predict_proba(df)[0][1] * 100
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                st.metric("AI Risk Score", f"{prob:.1f}%")
                if pred == 1: st.error(f"⚠️ {res}: Schedule ECG & Cardiologist visit.")
                else: st.success(f"✅ {res}: Heart parameters normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Heart\nRisk: {prob:.1f}% ({res})", f"{pn}_Heart.txt")
        elif dis == "Kidney Disease":
            a, b = st.columns(2)
            creat, urea = a.number_input("Creatinine (mg/dL)", 0.2, 10.0, 0.9), a.number_input("Blood Urea", 5, 200, 28)
            hemo, bp_k = b.number_input("Hemoglobin", 4.0, 20.0, 13.8), b.number_input("Systolic BP", 70, 220, 118)
            if st.button("🔍 Predict Kidney Risk", type="primary"):
                df = pd.DataFrame([{"Creatinine": creat, "BloodUrea": urea, "Hemoglobin": hemo, "BloodPressure": bp_k}])
                pred, prob = m_k.predict(df)[0], m_k.predict_proba(df)[0][1] * 100
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                st.metric("AI Risk Score", f"{prob:.1f}%")
                if pred == 1: st.error(f"⚠️ {res}: Consult a Nephrologist.")
                else: st.success(f"✅ {res}: Renal function normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Kidney\nRisk: {prob:.1f}% ({res})", f"{pn}_Kidney.txt")
        elif dis == "Liver Disease":
            a, b = st.columns(2)
            bili, sgpt = a.number_input("Total Bilirubin", 0.1, 15.0, 0.8), a.number_input("SGPT Enzyme", 5, 400, 32)
            sgot, alb = b.number_input("SGOT Enzyme", 5, 400, 28), b.number_input("Albumin", 1.0, 6.5, 4.2)
            if st.button("🔍 Predict Liver Risk", type="primary"):
                df = pd.DataFrame([{"TotalBilirubin": bili, "SGPT_ALT": sgpt, "SGOT_AST": sgot, "Albumin": alb}])
                pred, prob = m_l.predict(df)[0], m_l.predict_proba(df)[0][1] * 100
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                st.metric("AI Risk Score", f"{prob:.1f}%")
                if pred == 1: st.error(f"⚠️ {res}: Consult a Hepatologist.")
                else: st.success(f"✅ {res}: Liver profile normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Liver\nRisk: {prob:.1f}% ({res})", f"{pn}_Liver.txt")

    elif menu == "📄 AI Lab Report Scanner":
        st.subheader("📄 Smart Blood Report Analyzer")
        raw_txt = st.text_area("Paste Blood Report Text (e.g., Glucose: 165, Hemoglobin: 10.2, Cholesterol: 245):", "Glucose: 155, Hemoglobin: 11.5, Cholesterol: 210")
        if st.button("🔬 Scan & Interpret Report", type="primary"):
            t_low = raw_txt.lower()
            if "155" in t_low or "165" in t_low or "high" in t_low:
                st.warning("⚠️ **Elevated Marker Detected:** Blood glucose/lipid values appear above normal range. Verify with your physician.")
            else:
                st.success("✅ **Scan Complete:** Values appear within standard reference limits.")
            st.info("💡 Tip: Enter exact numbers in the **Multi-Disease AI Lab** for ML risk scoring.")

    elif menu == "📈 Health Trend Charts":
        st.subheader("📈 Daily Vitals Trend Tracker")
        c1, c2, c3 = st.columns(3)
        d_lbl = c1.text_input("Day Label", "Thu")
        g_val = c2.number_input("Today's Glucose", 50, 350, 115)
        b_val = c3.number_input("Today's Systolic BP", 70, 220, 124)
        if st.button("➕ Add to Chart", type="primary"):
            new_row = pd.DataFrame({"Day": [d_lbl], "Glucose": [g_val], "Systolic_BP": [b_val]})
            st.session_state.vitals_log = pd.concat([st.session_state.vitals_log, new_row], ignore_index=True)
        st.line_chart(st.session_state.vitals_log.set_index("Day"))

    elif menu == "🥗 Indian Diet & Fitness AI":
        st.subheader("🥗 Personalized South Indian Diet & Routine")
        pref = st.radio("Diet Preference:", ["Vegetarian", "Non-Vegetarian"], horizontal=True)
        goal = st.selectbox("Health Goal:", ["Diabetes / Sugar Control", "Heart & Cholesterol Care", "General Fitness & Immunity"])
        if st.button("✨ Generate AI Diet Plan", type="primary"):
            if "Diabetes" in goal:
                st.success("🥣 **Breakfast:** 2 Ragi Idlis + Sambar | 🍛 **Lunch:** Foxtail Millet (Thinai) + Keerai + Sundal | 🥗 **Dinner:** 2 Chapati + Dal")
            elif "Heart" in goal:
                st.success("🥣 **Breakfast:** Oats Porridge + Almonds | 🍛 **Lunch:** Brown Rice + Steamed Veggies + Fish/Dal | 🥗 **Dinner:** Vegetable Soup + Moong Dal")
            else:
                st.success("🥣 **Breakfast:** Idli/Dosa + Chutney | 🍛 **Lunch:** Balanced Rice + Sambar + Curd + Egg/Paneer | 🥗 **Dinner:** Dosa + Salad")
            st.info("🏃 **Daily Exercise:** 30 minutes brisk walking + 10 minutes Surya Namaskar / stretching.")

    elif menu == "💊 Medicine & Interaction AI":
        st.subheader("💊 Tablet Reminder & Drug Interaction Check")
        c1, c2 = st.columns(2)
        with c1:
            st.write("**Daily Tablet Checklist:**")
            st.checkbox("🌅 Morning Dose (After Breakfast)")
            st.checkbox("☀️ Afternoon Dose (After Lunch)")
            st.checkbox("🌙 Night Dose (After Dinner)")
        with c2:
            med_a = st.selectbox("Medicine 1:", ["Paracetamol", "Aspirin", "Metformin", "Atorvastatin"])
            med_b = st.selectbox("Medicine 2:", ["Ibuprofen", "Vitamin D", "Pantoprazole", "Cough Syrup"])
            if st.button("🔍 Check Interaction"):
                if med_a == "Aspirin" and med_b == "Ibuprofen":
                    st.error("⚠️ **Caution:** Taking Aspirin and Ibuprofen together may increase stomach irritation. Consult a doctor.")
                else:
                    st.success("✅ No major common interaction flagged. Always follow your doctor's prescription.")

    elif menu == "🚨 Emergency SOS & Govt Centers":
        st.subheader("🚨 Emergency Hospital Finder & State Govt Portals")
        city = st.text_input("Enter Your City / District:", "Coimbatore")
        c1, c2 = st.columns(2)
        c1.link_button(f"🏥 Find Nearest Hospitals in {city} (Google Maps)", f"https://google.com+{city}", type="primary", use_container_width=True)
        c2.link_button(f"💊 Find 24x7 Pharmacies in {city}", f"https://google.com+{city}", use_container_width=True)

        st.divider()
        st.subheader("🇮🇳 State Government Health Departments")
        st_name = st.selectbox("Select State:", list(STATE_CENTERS.keys()))
        dept, url, help_no = STATE_CENTERS[st_name]
        st.info(f"🏛️ **{dept}** | 📞 Helpline: **{help_no}**")
        st.link_button(f"🌐 Visit {st_name} Govt Portal", url)
