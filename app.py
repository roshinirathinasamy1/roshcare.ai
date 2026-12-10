import streamlit as st
import pandas as pd
import numpy as np
import random
from io import BytesIO
from gtts import gTTS
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime, timedelta

st.set_page_config(page_title="RoshCare AI | Ultra Health Suite", page_icon="💠", layout="wide")

@st.cache_resource
def load_models():
    np.random.seed(42)
    n = 250
    df_d = pd.DataFrame({"Pregnancies": np.random.randint(0, 15, n), "Glucose": np.random.randint(70, 200, n), "BloodPressure": np.random.randint(50, 110, n), "SkinThickness": np.random.randint(10, 50, n), "Insulin": np.random.randint(15, 276, n), "BMI": np.round(np.random.uniform(18.0, 45.0, n), 1), "DPF": np.round(np.random.uniform(0.1, 2.0, n), 2), "Age": np.random.randint(21, 75, n)})
    d_mod = RandomForestClassifier(n_estimators=30, random_state=42).fit(df_d, ((df_d["Glucose"] > 140) | ((df_d["BMI"] > 33) & (df_d["Age"] > 45))).astype(int))
    df_h = pd.DataFrame({"age": np.random.randint(29, 77, n), "sex": np.random.randint(0, 2, n), "cp": np.random.randint(0, 4, n), "trestbps": np.random.randint(94, 200, n), "chol": np.random.randint(126, 400, n), "fbs": np.random.randint(0, 2, n), "thalach": np.random.randint(71, 202, n), "exang": np.random.randint(0, 2, n)})
    h_mod = RandomForestClassifier(n_estimators=30, random_state=42).fit(df_h, (((df_h["chol"] > 240) & (df_h["trestbps"] > 140)) | (df_h["cp"] >= 2)).astype(int))
    c = load_breast_cancer()
    cols = ["mean radius", "mean texture", "mean perimeter", "mean area", "mean smoothness"]
    c_mod = RandomForestClassifier(n_estimators=30, random_state=42).fit(pd.DataFrame(c.data, columns=c.feature_names)[cols], c.target)
    return d_mod, h_mod, c_mod

for k, v in [("users", {"rosh": "1234"}), ("user", ""), ("score", 0), ("q_idx", 0), ("water", 0), ("diary", []), ("chat", [("assistant", "Hi! Ask me any health question or click voice playback!")])]:
    if k not in st.session_state: st.session_state[k] = v

QUIZ = [("Human body water %?", ["20%", "60%", "95%"], "60%"), ("Best vitamin for eyes?", ["Vitamin A", "Vitamin K", "Vitamin B12"], "Vitamin A"), ("Sunlight vitamin?", ["Vitamin C", "Vitamin D", "Vitamin E"], "Vitamin D"), ("Adult sleep hours?", ["3-4 Hrs", "7-8 Hrs", "14 Hrs"], "7-8 Hrs")]
TIPS = ["🦸‍♂️ Hero Tip: Drink 8 glasses of water to supercharge your brain!", "🌟 Super Power: 7 hours of sleep makes your memory 2x stronger!", "🍎 Health Shield: Eat colorful fruits & veggies every day!"]

def get_rank(pts):
    exp = (datetime.now() + timedelta(days=7)).strftime("%d %b %Y")
    if pts >= 30: return f"💎 DIAMOND CHAMPION (Till {exp})"
    if pts >= 20: return f"🥇 GOLD MASTER (Till {exp})"
    if pts >= 10: return f"🥈 SILVER HERO (Till {exp})"
    return "🌱 Rising Star (Score 10+ for Silver!)"

if not st.session_state.user:
    _, c2, _ = st.columns([1, 1.3, 1])
    with c2:
        st.title("💠 RoshCare AI")
        st.success(random.choice(TIPS))
        t1, t2 = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t1:
            u, p = st.text_input("Username", key="lu").strip().lower(), st.text_input("Password", type="password", key="lp")
            if st.button("Login", type="primary", use_container_width=True):
                if u in st.session_state.users and st.session_state.users[u] == p:
                    st.session_state.user = u.capitalize()
                    st.rerun()
                else: st.error("Invalid! Demo: rosh / 1234")
            st.info("Demo: **rosh** / **1234**")
        with t2:
            nu, npw = st.text_input("New Username").strip().lower(), st.text_input("New Password", type="password")
            if st.button("Join & Play", type="primary", use_container_width=True):
                if len(nu) >= 2 and len(npw) >= 4 and nu not in st.session_state.users:
                    st.session_state.users[nu] = npw
                    st.session_state.user = nu.capitalize()
                    st.rerun()
                else: st.warning("Min 2 char user & 4 char password.")
else:
    d_mod, h_mod, c_mod = load_models()
    st.sidebar.title("💠 RoshCare AI")
    st.sidebar.success(f"👋 Hi, **{st.session_state.user}**!")
    st.sidebar.info(get_rank(st.session_state.score))
    menu = st.sidebar.radio("Explore:", ["🎙️ AI Doctor & Voice Chat", "💊 Smart Tablet Guide", "🎮 Kids Champions Game", "👵 Elders Care & Fun", "🩺 Multi-Disease Lab", "📔 My Health Diary"])
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.user = ""
        st.rerun()

    st.title("💠 RoshCare AI — All-Age Smart Health Universe")
    st.info(f"🎖️ **Status:** {get_rank(st.session_state.score)}")

    if menu == "🎙️ AI Doctor & Voice Chat":
        for r, m in st.session_state.chat: st.chat_message(r).write(m)
        if st.button("🔊 Listen to Last AI Reply"):
            tts = gTTS(st.session_state.chat[-1][1])
            fp = BytesIO()
            tts.write_to_fp(fp)
            st.audio(fp.getvalue(), format="audio/mp3")
        q = st.chat_input("Ask AI Doctor about fever, cold, diet, stress...")
        if q:
            st.session_state.chat.append(("user", q))
            ans = "Rest well, stay hydrated with warm water, and consult a General Physician if fever persists." if "fever" in q.lower() else "Eat balanced meals with fruits, vegetables, and walk 30 minutes daily!"
            st.session_state.chat.append(("assistant", ans))
            st.rerun()

    elif menu == "💊 Smart Tablet Guide":
        sym = st.selectbox("Select Symptom:", ["Mild Fever / Body Pain", "Acidity / Gas", "Common Cold / Allergy", "Headache / Stress"])
        if st.button("🔍 Get AI Care & Specialist Advice", type="primary"):
            guide = {"Mild Fever / Body Pain": ("Paracetamol (Consult Doctor for dose)", "General Physician"), "Acidity / Gas": ("Antacid / Pantoprazole (Before food)", "Gastroenterologist"), "Common Cold / Allergy": ("Cetirizine / Steam Inhalation", "ENT Specialist"), "Headache / Stress": ("Hydration + Rest (Avoid excess screen)", "Neurologist")}
            med, doc = guide[sym]
            st.success(f"💊 **Common Care:** {med}")
            st.info(f"👨‍⚕️ **Recommended Specialist:** {doc}")
            st.caption("⚠️ Always verify dosage with a certified doctor or pharmacist.")

    elif menu == "🎮 Kids Champions Game":
        st.metric("🏆 Score", f"{st.session_state.score} Pts")
        qt, opts, ans = QUIZ[st.session_state.q_idx % len(QUIZ)]
        ch = st.radio(f"Q{st.session_state.q_idx + 1}: {qt}", opts, key=f"q_{st.session_state.q_idx}")
        b1, b2 = st.columns(2)
        if b1.button("✅ Check", type="primary"):
            if ch == ans:
                st.session_state.score += 10
                st.balloons()
                st.success("🎉 +10 Points!")
            else: st.error(f"❌ Answer: {ans}")
        if b2.button("➡️ Next"):
            st.session_state.q_idx += 1
            st.rerun()

    elif menu == "👵 Elders Care & Fun":
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🥤 Water & Vitals")
            st.progress(min(st.session_state.water / 8, 1.0))
            if st.button("➕ Drink 1 Glass"): st.session_state.water += 1; st.rerun()
            bp, sg = st.number_input("Systolic BP", 80, 220, 120), st.number_input("Fasting Sugar", 50, 350, 95)
            if st.button("Check Vitals"): st.error("⚠️ High! See Doctor.") if (bp > 140 or sg > 126) else st.success("✅ Normal!")
        with c2:
            st.subheader("🎭 Elders Brain Riddle & Laugh")
            st.info("🧩 **Riddle:** What has keys that open no locks, space but no room? -> **A Keyboard!**")
            st.success("😄 **Daily Smile:** Laughter is the best medicine — and it has zero side effects!")

    elif menu == "🩺 Multi-Disease Lab":
        pn = st.text_input("Patient Name", value=st.session_state.user)
        t = st.selectbox("Select Lab Test:", ["Diabetes", "Heart Disease", "Breast Cancer"])
        if t == "Diabetes":
            c1, c2 = st.columns(2)
            preg, gluc, bp, skin = c1.number_input("Pregnancies", 0, 20, 1), c1.number_input("Glucose", 0, 300, 110), c1.number_input("BP", 0, 200, 72), c1.number_input("Skin", 0, 100, 20)
            ins, bmi, dpf, age = c2.number_input("Insulin", 0, 900, 80), c2.number_input("BMI", 0.0, 70.0, 24.5), c2.number_input("Pedigree", 0.0, 3.0, 0.50), c2.number_input("Age", 1, 120, 30)
            if st.button("✨ Predict Diabetes", type="primary"):
                df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
                res = "High Risk (Diabetic)" if d_mod.predict(df)[0] == 1 else "Low Risk (Normal)"
                st.warning(f"Result: **{res}**")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Diabetes\nResult: {res}", f"{pn}_Diabetes.txt")
        elif t == "Heart Disease":
            c1, c2 = st.columns(2)
            age, sex, cp, bp = c1.number_input("Age", 1, 120, 45), c1.selectbox("Gender (1=M,0=F)", [1, 0]), c1.selectbox("Chest Pain (0-3)", [0, 1, 2, 3]), c1.number_input("Resting BP", 50, 250, 120)
            chol, fbs, hr, exang = c2.number_input("Cholesterol", 100, 600, 200), c2.selectbox("Sugar>120 (1=Y,0=N)", [0, 1]), c2.number_input("Max HR", 50, 250, 150), c2.selectbox("Angina (1=Y,0=N)", [0, 1])
            if st.button("✨ Predict Heart", type="primary"):
                df = pd.DataFrame([{"age": age, "sex": sex, "cp": cp, "trestbps": bp, "chol": chol, "fbs": fbs, "thalach": hr, "exang": exang}])
                res = "High Risk (Cardiac)" if h_mod.predict(df)[0] == 1 else "Low Risk (Healthy)"
                st.warning(f"Result: **{res}**")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Heart\nResult: {res}", f"{pn}_Heart.txt")
        elif t == "Breast Cancer":
            c1, c2 = st.columns(2)
            rad, tex, per = c1.number_input("Mean Radius", 5.0, 35.0, 14.0), c1.number_input("Mean Texture", 5.0, 45.0, 19.0), c1.number_input("Mean Perimeter", 40.0, 200.0, 90.0)
            area, smo = c2.number_input("Mean Area", 100.0, 2600.0, 600.0), c2.number_input("Mean Smoothness", 0.01, 0.30, 0.09)
            if st.button("✨ Predict Tumor", type="primary"):
                df = pd.DataFrame([{"mean radius": rad, "mean texture": tex, "mean perimeter": per, "mean area": area, "mean smoothness": smo}])
                res = "Malignant (High Risk)" if c_mod.predict(df)[0] == 0 else "Benign (Safe)"
                st.warning(f"Result: **{res}**")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Oncology\nResult: {res}", f"{pn}_Oncology.txt")

    elif menu == "📔 My Health Diary":
        note = st.text_area("Write today's health feeling, food, or exercise:")
        if st.button("💾 Save Diary Entry", type="primary"):
            if note.strip():
                st.session_state.diary.append({"Date": datetime.now().strftime("%d-%b %H:%M"), "Note": note.strip()})
                st.success("✅ Saved to your personal diary!")
        if st.session_state.diary:
            st.table(pd.DataFrame(st.session_state.diary))

                
