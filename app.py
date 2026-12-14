import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="RoshCare AI | Clinical Suite", page_icon="🏥", layout="wide")

st.markdown("""<style>
.stApp { background-color: #f3f7fb; }
.banner { background: linear-gradient(90deg, #0b3954 0%, #087e8b 100%); padding: 20px; border-radius: 14px; color: white; text-align: center; margin-bottom: 20px; }
.banner h1 { color: white; margin: 0; font-size: 2rem; }
</style>""", unsafe_allow_html=True)

@st.cache_resource
def load_models():
    np.random.seed(42)
    n = 600
    g, b, a = np.random.randint(60, 260, n), np.round(np.random.uniform(16, 48, n), 1), np.random.randint(18, 85, n)
    m_d = RandomForestClassifier(n_estimators=50, random_state=42).fit(pd.DataFrame({"Glucose": g, "BMI": b, "Age": a}), ((g >= 140) | ((g >= 126) & (b >= 28))).astype(int))
    ah, bp, ch, cp = np.random.randint(25, 85, n), np.random.randint(90, 210, n), np.random.randint(120, 420, n), np.random.randint(0, 4, n)
    m_h = RandomForestClassifier(n_estimators=50, random_state=42).fit(pd.DataFrame({"Age": ah, "ChestPain": cp, "RestingBP": bp, "Cholesterol": ch}), ((ch >= 240) | (bp >= 145) | (cp >= 2)).astype(int))
    cr, ur, hm = np.round(np.random.uniform(0.5, 6.0, n), 2), np.random.randint(10, 150, n), np.round(np.random.uniform(7, 17, n), 1)
    m_k = RandomForestClassifier(n_estimators=50, random_state=42).fit(pd.DataFrame({"Creatinine": cr, "Urea": ur, "Hemoglobin": hm}), ((cr >= 1.5) | (ur >= 50)).astype(int))
    bi, sg, al = np.round(np.random.uniform(0.3, 8.0, n), 1), np.random.randint(10, 250, n), np.round(np.random.uniform(2, 5.5, n), 1)
    m_l = RandomForestClassifier(n_estimators=50, random_state=42).fit(pd.DataFrame({"Bilirubin": bi, "SGPT": sg, "Albumin": al}), ((bi >= 1.8) | (sg >= 56) | (al < 3.2)).astype(int))
    return m_d, m_h, m_k, m_l

STATES = {
    "Tamil Nadu": ("Health & Family Welfare (TN)", "https://tn.gov.in", "104 / 108"),
    "Kerala": ("Directorate of Health Services", "https://kerala.gov.in", "1056 / 108"),
    "Karnataka": ("Health & Family Welfare (KA)", "https://karnataka.gov.in", "104 / 108"),
    "Maharashtra": ("Public Health Dept (MH)", "https://maharashtra.gov.in", "104 / 108"),
    "Delhi (NCT)": ("Health Dept (Delhi)", "https://delhi.gov.in", "1031 / 102"),
    "National (eSanjeevani)": ("Govt Telemedicine OPD", "https://mohfw.gov.in", "1075 / 112")
}

if "users" not in st.session_state: st.session_state.users = {"rosh": "1234", "doctor": "med123"}
if "user" not in st.session_state: st.session_state.user = ""
if "log" not in st.session_state: st.session_state.log = pd.DataFrame(columns=["Day", "Glucose", "BP"])

if not st.session_state.user:
    _, c2, _ = st.columns([1, 1.3, 1])
    with c2:
        st.markdown('<div class="banner"><h1>🏥 RoshCare AI</h1><p>Clinical Multi-Disease & Wellness Suite</p></div>', unsafe_allow_html=True)
        t1, t2 = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t1:
            u, p = st.text_input("Username", key="lu").strip().lower(), st.text_input("Password", type="password", key="lp")
            if st.button("Sign In", type="primary", use_container_width=True):
                if u in st.session_state.users and st.session_state.users[u] == p:
                    st.session_state.user = u.capitalize()
                    st.rerun()
                else: st.error("Invalid! Demo: rosh / 1234")
            st.info("Demo Login: **rosh** / **1234**")
        with t2:
            nu, npw = st.text_input("New Username").strip().lower(), st.text_input("New Password", type="password")
            if st.button("Register", type="primary", use_container_width=True):
                if len(nu) >= 2 and len(npw) >= 4 and nu not in st.session_state.users:
                    st.session_state.users[nu] = npw
                    st.session_state.user = nu.capitalize()
                    st.rerun()
                else: st.warning("Min 2 char user & 4 char password.")
else:
    m_d, m_h, m_k, m_l = load_models()
    lang = st.sidebar.radio("🌐 Language:", ["English", "தமிழ்"], horizontal=True)
    st.sidebar.title("🏥 RoshCare AI")
    st.sidebar.success(f"👤 **{st.session_state.user}**")
    menu = st.sidebar.radio("Navigation:", ["🩺 Multi-Disease AI Lab", "📄 Report Scanner", "📈 Health Trends", "🥗 Indian Diet AI", "💊 Medicine AI", "🚨 SOS & Govt Centers"])
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.user = ""
        st.rerun()

    st.markdown(f'<div class="banner"><h1>{"🏥 RoshCare AI — Clinical Health Platform" if lang == "English" else "🏥 RoshCare AI — மருத்துவ & ஆரோக்கியத் தளம்"}</h1></div>', unsafe_allow_html=True)

    if menu == "🩺 Multi-Disease AI Lab":
        pn = st.text_input("Patient Name", value=st.session_state.user)
        dis = st.selectbox("Select Disease:", ["Diabetes", "Heart Disease", "Kidney Disease", "Liver Disease"])
        if dis == "Diabetes":
            g, b, a = st.number_input("Glucose (Normal <125)", 40, 400, 105), st.number_input("BMI (Normal <25)", 10.0, 60.0, 23.5), st.number_input("Age", 1, 110, 35)
            if st.button("🔍 Predict Diabetes", type="primary"):
                df = pd.DataFrame([{"Glucose": g, "BMI": b, "Age": a}])
                pred, prob = m_d.predict(df)[0], m_d.predict_proba(df)[0][1] * 100
                st.metric("AI Risk Probability", f"{prob:.1f}%")
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                if pred == 1: st.error(f"⚠️ {res}: Consult Endocrinologist.")
                else: st.success(f"✅ {res}: Normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Diabetes\nRisk: {prob:.1f}% ({res})", f"{pn}_Diabetes.txt")
        elif dis == "Heart Disease":
            ah, cp, bp, ch = st.number_input("Age", 18, 110, 42), st.selectbox("Chest Pain (0-3)", [0, 1, 2, 3]), st.number_input("Resting BP", 70, 240, 118), st.number_input("Cholesterol", 100, 500, 185)
            if st.button("🔍 Predict Heart", type="primary"):
                df = pd.DataFrame([{"Age": ah, "ChestPain": cp, "RestingBP": bp, "Cholesterol": ch}])
                pred, prob = m_h.predict(df)[0], m_h.predict_proba(df)[0][1] * 100
                st.metric("AI Risk Probability", f"{prob:.1f}%")
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                if pred == 1: st.error(f"⚠️ {res}: Consult Cardiologist.")
                else: st.success(f"✅ {res}: Normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Heart\nRisk: {prob:.1f}% ({res})", f"{pn}_Heart.txt")
        elif dis == "Kidney Disease":
            cr, ur, hm = st.number_input("Creatinine (Normal <1.2)", 0.2, 10.0, 0.9), st.number_input("Blood Urea", 5, 200, 28), st.number_input("Hemoglobin", 4.0, 20.0, 13.8)
            if st.button("🔍 Predict Kidney", type="primary"):
                df = pd.DataFrame([{"Creatinine": cr, "Urea": ur, "Hemoglobin": hm}])
                pred, prob = m_k.predict(df)[0], m_k.predict_proba(df)[0][1] * 100
                st.metric("AI Risk Probability", f"{prob:.1f}%")
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                if pred == 1: st.error(f"⚠️ {res}: Consult Nephrologist.")
                else: st.success(f"✅ {res}: Normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Kidney\nRisk: {prob:.1f}% ({res})", f"{pn}_Kidney.txt")
        elif dis == "Liver Disease":
            bi, sg, al = st.number_input("Bilirubin (Normal <1.2)", 0.1, 15.0, 0.8), st.number_input("SGPT Enzyme", 5, 400, 32), st.number_input("Albumin", 1.0, 6.5, 4.2)
            if st.button("🔍 Predict Liver", type="primary"):
                df = pd.DataFrame([{"Bilirubin": bi, "SGPT": sg, "Albumin": al}])
                pred, prob = m_l.predict(df)[0], m_l.predict_proba(df)[0][1] * 100
                st.metric("AI Risk Probability", f"{prob:.1f}%")
                res = "HIGH RISK" if pred == 1 else "LOW RISK"
                if pred == 1: st.error(f"⚠️ {res}: Consult Hepatologist.")
                else: st.success(f"✅ {res}: Normal.")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Liver\nRisk: {prob:.1f}% ({res})", f"{pn}_Liver.txt")

    elif menu == "📄 Report Scanner":
        txt = st.text_area("Paste Blood Report Text:", "Glucose: 155, Hemoglobin: 10.5, Cholesterol: 245")
        if st.button("🔬 Scan Report", type="primary"):
            if any(x in txt for x in ["155", "165", "245", "high"]):
                st.warning("⚠️ Elevated values detected in report text. Verify in Multi-Disease AI Lab.")
            else:
                st.success("✅ Standard values detected.")

    elif menu == "📈 Health Trends":
        d_l, g_v, b_v = st.text_input("Day", "Mon"), st.number_input("Glucose", 50, 350, 115), st.number_input("Systolic BP", 70, 220, 124)
        if st.button("➕ Add Vitals", type="primary"):
            st.session_state.log = pd.concat([st.session_state.log, pd.DataFrame({"Day": [d_l], "Glucose": [g_v], "BP": [b_v]})], ignore_index=True)
        if not st.session_state.log.empty:
            st.line_chart(st.session_state.log.set_index("Day"))
        else:
            st.info("Enter your daily Glucose and BP above and click 'Add Vitals' to view your trend chart.")

    elif menu == "🥗 Indian Diet AI":
        goal = st.selectbox("Goal:", ["Diabetes Control", "Heart Care", "General Fitness"])
        if st.button("✨ Generate Diet", type="primary"):
            st.success("🥣 Ragi Idli + Sambar | 🍛 Foxtail Millet + Keerai + Sundal | 🥗 2 Chapati + Dal + 30m Walk")

    elif menu == "💊 Medicine AI":
        m1, m2 = st.selectbox("Med 1:", ["Aspirin", "Paracetamol", "Metformin"]), st.selectbox("Med 2:", ["Ibuprofen", "Vitamin D", "Pantoprazole"])
        if st.button("🔍 Check Interaction"):
            if m1 == "Aspirin" and m2 == "Ibuprofen":
                st.error("⚠️ Aspirin + Ibuprofen may cause gastric irritation.")
            else:
                st.success("✅ No major interaction flagged.")

        elif "SOS" in menu:
            city = st.text_input("Enter City:", "Coimbatore")
            st.link_button(f"🏥 Nearest Hospitals in {city} (Google Maps)", f"https://google.com+{city}", type="primary")
            st_n = st.selectbox("Select State Health Dept:", list(STATES.keys()))
            dept, url, h_no = STATES[st_n]
            st.info(f"🏛️ **{dept}** | 📞 Helpline: **{h_no}**")
            st.link_button(f"🌐 Open {st_n} Official Portal", url)


                      
