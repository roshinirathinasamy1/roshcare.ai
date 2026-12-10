import streamlit as st
import pandas as pd
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime, timedelta

st.set_page_config(page_title="RoshCare AI | Champions", page_icon="💠", layout="wide")

@st.cache_resource
def load_models():
    np.random.seed(42)
    n = 400
    df_d = pd.DataFrame({
        "Pregnancies": np.random.randint(0, 15, n), "Glucose": np.random.randint(70, 200, n),
        "BloodPressure": np.random.randint(50, 110, n), "SkinThickness": np.random.randint(10, 50, n),
        "Insulin": np.random.randint(15, 276, n), "BMI": np.round(np.random.uniform(18.0, 45.0, n), 1),
        "DPF": np.round(np.random.uniform(0.1, 2.0, n), 2), "Age": np.random.randint(21, 75, n)
    })
    y_d = ((df_d["Glucose"] > 140) | ((df_d["BMI"] > 33) & (df_d["Age"] > 45))).astype(int)
    d_mod = RandomForestClassifier(n_estimators=50, random_state=42).fit(df_d, y_d)

    df_h = pd.DataFrame({
        "age": np.random.randint(29, 77, n), "sex": np.random.randint(0, 2, n),
        "cp": np.random.randint(0, 4, n), "trestbps": np.random.randint(94, 200, n),
        "chol": np.random.randint(126, 400, n), "fbs": np.random.randint(0, 2, n),
        "thalach": np.random.randint(71, 202, n), "exang": np.random.randint(0, 2, n)
    })
    y_h = (((df_h["chol"] > 240) & (df_h["trestbps"] > 140)) | (df_h["cp"] >= 2)).astype(int)
    h_mod = RandomForestClassifier(n_estimators=50, random_state=42).fit(df_h, y_h)

    cancer = load_breast_cancer()
    cols = ["mean radius", "mean texture", "mean perimeter", "mean area", "mean smoothness"]
    df_c = pd.DataFrame(cancer.data, columns=cancer.feature_names)[cols]
    c_mod = RandomForestClassifier(n_estimators=50, random_state=42).fit(df_c, cancer.target)
    return d_mod, h_mod, c_mod

for k, v in [("users", {"rosh": "1234"}), ("user", ""), ("score", 0), ("q_idx", 0), ("water", 0), ("chat", [("assistant", "Hello! Ask me any health question!")])]:
    if k not in st.session_state:
        st.session_state[k] = v

QUIZ = [
    ("Human body water percentage?", ["20%", "60%", "95%"], "60%"),
    ("Best vitamin for eyesight?", ["Vitamin A (Carrots)", "Vitamin K", "Vitamin B12"], "Vitamin A (Carrots)"),
    ("Vitamin from morning sunlight?", ["Vitamin C", "Vitamin D", "Vitamin E"], "Vitamin D"),
    ("Recommended daily adult sleep?", ["3-4 Hours", "7-8 Hours", "14 Hours"], "7-8 Hours"),
    ("Mineral for strong bones?", ["Calcium (Milk, Ragi)", "Sugar", "Sodium"], "Calcium (Milk, Ragi)"),
    ("Vitamin that boosts immunity?", ["Vitamin C (Amla, Lemon)", "Vitamin K", "Iron"], "Vitamin C (Amla, Lemon)")
]

def get_rank(pts):
    exp = (datetime.now() + timedelta(days=7)).strftime("%d %b %Y")
    if pts >= 50: return f"💎 Level 1: DIAMOND CHAMPION (Valid till {exp})"
    if pts >= 30: return f"🥇 Level 2: GOLD MASTER (Valid till {exp})"
    if pts >= 10: return f"🥈 Level 3: SILVER HERO (Valid till {exp})"
    return "🌱 Starter Explorer (Score 10+ pts for Silver Title!)"

if not st.session_state.user:
    c1, c2, c3 = st.columns([1, 1.2, 1])
    with c2:
        st.title("💠 RoshCare AI")
        t1, t2 = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t1:
            u = st.text_input("Username", key="lu").strip().lower()
            p = st.text_input("Password", type="password", key="lp")
            if st.button("Login", type="primary", use_container_width=True):
                if u in st.session_state.users and st.session_state.users[u] == p:
                    st.session_state.user = u.capitalize()
                    st.rerun()
                else:
                    st.error("Invalid! Demo: rosh / 1234")
            st.info("Demo Login: **rosh** / **1234**")
        with t2:
            nu = st.text_input("Choose Username").strip().lower()
            npw = st.text_input("Create Password", type="password")
            if st.button("Join & Play", type="primary", use_container_width=True):
                if len(nu) >= 2 and len(npw) >= 4 and nu not in st.session_state.users:
                    st.session_state.users[nu] = npw
                    st.session_state.user = nu.capitalize()
                    st.rerun()
                else:
                    st.warning("Enter valid username & 4+ char password.")
else:
    d_mod, h_mod, c_mod = load_models()
    st.sidebar.title("💠 RoshCare AI")
    st.sidebar.success(f"👋 Welcome, **{st.session_state.user}**!")
    st.sidebar.info(get_rank(st.session_state.score))
    menu = st.sidebar.radio("Explore:", ["🏆 Champions Quiz", "🤖 AI Coach & Mood", "👵 Elders & Water", "🩺 Disease Lab", "📊 Wellness Score"])
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.user = ""
        st.rerun()

    st.title("💠 RoshCare AI — Smart Health Suite")
    st.info(f"🎖️ **Title:** {get_rank(st.session_state.score)}")

    if menu == "🏆 Champions Quiz":
        st.metric("🏆 Points", f"{st.session_state.score} Pts")
        st.write("**Ranks:** 🥈 Silver (10) | 🥇 Gold (30) | 💎 Diamond (50)")
        qt, opts, ans = QUIZ[st.session_state.q_idx % len(QUIZ)]
        ch = st.radio(f"Q{st.session_state.q_idx + 1}: {qt}", opts, key=f"q_{st.session_state.q_idx}")
        b1, b2 = st.columns(2)
        if b1.button("✅ Submit Answer", type="primary"):
            if ch == ans:
                st.session_state.score += 10
                st.balloons()
                st.success("🎉 Correct! +10 Points!")
            else:
                st.error(f"❌ Wrong! Answer: {ans}")
        if b2.button("➡️ Next Question"):
            st.session_state.q_idx += 1
            st.rerun()

    elif menu == "🤖 AI Coach & Mood":
        mood = st.selectbox("Today's Mood:", ["Happy 😊", "Stressed 😰", "Tired 😴"])
        if st.button("✨ Get Mood Tip"):
            st.info("🧘 Take 5 deep breaths & rest eyes!" if "Stressed" in mood else "💧 Drink water & eat fruits!")
        for r, m in st.session_state.chat:
            st.chat_message(r).write(m)
        q = st.chat_input("Ask health doubt...")
        if q:
            st.session_state.chat.append(("user", q))
            ans = "🌡️ Rest & drink warm fluids." if "fever" in q.lower() else "🥗 Eat millets, fruits & walk 30 mins daily!"
            st.session_state.chat.append(("assistant", ans))
            st.rerun()

    elif menu == "👵 Elders & Water":
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🥤 Water Tracker (8 Glasses)")
            st.progress(min(st.session_state.water / 8, 1.0))
            st.write(f"**{st.session_state.water} / 8 Glasses**")
            if st.button("➕ Drink 1 Glass"):
                st.session_state.water += 1
                st.rerun()
            st.checkbox("💊 Morning Tablets")
            st.checkbox("💊 Night Tablets")
        with c2:
            st.subheader("👴👵 Elders Vitals")
            bp = st.number_input("Systolic BP", 80, 220, 120)
            sg = st.number_input("Fasting Sugar", 50, 350, 95)
            if st.button("Check Vitals"):
                if bp > 140 or sg > 126: st.error("⚠️ Elevated! Consult a doctor.")
                else: st.success("✅ Normal Range!")

    elif menu == "🩺 Disease Lab":
        pn = st.text_input("Patient Name", value=st.session_state.user)
        t = st.selectbox("Select Test:", ["Diabetes", "Heart Disease", "Breast Cancer"])
        if t == "Diabetes":
            c1, c2 = st.columns(2)
            preg, gluc = c1.number_input("Pregnancies", 0, 20, 1), c1.number_input("Glucose", 0, 300, 110)
            bp, skin = c1.number_input("BP", 0, 200, 72), c1.number_input("Skin Thickness", 0, 100, 20)
            ins, bmi = c2.number_input("Insulin", 0, 900, 80), c2.number_input("BMI", 0.0, 70.0, 24.5)
            dpf, age = c2.number_input("Pedigree", 0.0, 3.0, 0.50), c2.number_input("Age", 1, 120, 30)
            if st.button("✨ Predict Diabetes", type="primary"):
                df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
                res = "High Risk (Diabetic)" if d_mod.predict(df)[0] == 1 else "Low Risk (Normal)"
                st.warning(f"Result: **{res}**")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Diabetes\nResult: {res}", f"{pn}_Diabetes.txt")
        elif t == "Heart Disease":
            c1, c2 = st.columns(2)
            age, sex = c1.number_input("Age", 1, 120, 45), c1.selectbox("Gender (1=M, 0=F)", [1, 0])
            cp, bp = c1.selectbox("Chest Pain (0-3)", [0, 1, 2, 3]), c1.number_input("Resting BP", 50, 250, 120)
            chol, fbs = c2.number_input("Cholesterol", 100, 600, 200), c2.selectbox("Fasting Sugar > 120 (1=Y, 0=N)", [0, 1])
            hr, exang = c2.number_input("Max Heart Rate", 50, 250, 150), c2.selectbox("Exercise Angina (1=Y, 0=N)", [0, 1])
            if st.button("✨ Predict Heart", type="primary"):
                df = pd.DataFrame([{"age": age, "sex": sex, "cp": cp, "trestbps": bp, "chol": chol, "fbs": fbs, "thalach": hr, "exang": exang}])
                res = "High Risk (Cardiac)" if h_mod.predict(df)[0] == 1 else "Low Risk (Healthy)"
                st.warning(f"Result: **{res}**")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Heart\nResult: {res}", f"{pn}_Heart.txt")
        elif t == "Breast Cancer":
            c1, c2 = st.columns(2)
            rad, tex = c1.number_input("Mean Radius", 5.0, 35.0, 14.0), c1.number_input("Mean Texture", 5.0, 45.0, 19.0)
            per, area = c1.number_input("Mean Perimeter", 40.0, 200.0, 90.0), c2.number_input("Mean Area", 100.0, 2600.0, 600.0)
            smo = c2.number_input("Mean Smoothness", 0.01, 0.30, 0.09)
            if st.button("✨ Predict Tumor", type="primary"):
                                df = pd.DataFrame([{"mean radius": rad, "mean texture": tex, "mean perimeter": per, "mean area": area, "mean smoothness": smo}])
                res = "Malignant (High Risk)" if c_mod.predict(df)[0] == 0 else "Benign (Safe)"
                st.warning(f"Result: **{res}**")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Oncology\nResult: {res}", f"{pn}_Oncology.txt")

    elif menu == "📊 Wellness Score":
        h = st.number_input("Height (cm)", 100, 230, 165)
        w = st.number_input("Weight (kg)", 30, 200, 62)
        sl = st.slider("Daily Sleep (Hours)", 3, 12, 7)
        if st.button("⚡ Calculate Score", type="primary"):
            bmi = w / ((h / 100) ** 2)
            sc = 70 + (20 if 18.5 <= bmi <= 24.9 else 0) + (10 if sl >= 7 else 0)
            st.metric("AI Wellness Score", f"{sc} / 100")
            st.info("🌟 Excellent Health!" if sc >= 85 else "👍 Good Health!")

