import streamlit as st
import pandas as pd
import pickle
import random

st.set_page_config(page_title="RoshCare AI", page_icon="💠", layout="wide")

if "users_db" not in st.session_state:
    st.session_state.users_db = {"rosh": {"password": "1234", "name": "Rosh"}}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = ""
if "water_count" not in st.session_state:
    st.session_state.water_count = 0
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "chat" not in st.session_state:
    st.session_state.chat = [{"role": "assistant", "msg": "Vanakkam! Naan unga RoshCare AI Buddy. Health doubt kelunga!"}]

if not st.session_state.logged_in:
    c1, c2, c3 = st.columns([1, 1.3, 1])
    with c2:
        st.title("💠 RoshCare AI")
        st.caption("Kids, Youth & Elders — Smart AI Health Companion")
        t1, t2 = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t1:
            u = st.text_input("Username", key="lu")
            p = st.text_input("Password", type="password", key="lp")
            if st.button("Enter RoshCare AI", type="primary", use_container_width=True):
                uc = u.strip().lower()
                if uc in st.session_state.users_db and st.session_state.users_db[uc]["password"] == p:
                    st.session_state.logged_in = True
                    st.session_state.current_user = st.session_state.users_db[uc]["name"]
                    st.rerun()
                else:
                    st.error("Invalid! Demo Login: rosh / 1234")
            st.info("Demo Login: **rosh** / **1234**")
        with t2:
            nn = st.text_input("Full Name")
            nu = st.text_input("Choose Username")
            npw = st.text_input("Create Password", type="password")
            if st.button("Join RoshCare AI", type="primary", use_container_width=True):
                ur = nu.strip().lower()
                if not nn.strip() or not ur or len(npw) < 4:
                    st.warning("Fill all fields (Min 4 char password).")
                elif ur in st.session_state.users_db:
                    st.error("Username taken!")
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
    st.sidebar.success(f"👋 Hi, **{st.session_state.current_user}**!")
    menu = st.sidebar.radio("✨ Explore:", ["🔥 Daily Feed & AI Chat", "🎮 Kids & Youth Quiz", "💧 Water & Elders Care", "🤖 AI Symptom Checker", "🩺 Clinical Disease Lab", "📊 Wellness & BMI Score"])
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

    if menu == "🔥 Daily Feed & AI Chat":
        st.title("🔥 Daily Health Feed & AI Buddy")
        tips = ["🥗 Saapadu munnadi 1 glass water kudicha digestion super-aa irukum!", "👀 Screen paakum pothu 20 mins-ku oru thadava 20 feet thooram paarunga.", "🧠 Daily 7-8 hours thoonguna memory power 40% athigamaagum!", "❤️ Daily 30 mins walking heart disease risk-a paathi-aa kuraiyum."]
        st.info(random.choice(tips))
        if st.button("🔄 Next Tip"):
            st.rerun()
        st.divider()
        for c in st.session_state.chat:
            with st.chat_message(c["role"]):
                st.write(c["msg"])
        q = st.chat_input("Ask about fever, diet, sleep, sugar...")
        if q:
            st.session_state.chat.append({"role": "user", "msg": q})
            ql = q.lower()
            ans = "🌡️ Rest edunga, warm water kudunga. 2 naal mela fever iruntha Doctor paarunga." if ("fever" in ql or "cold" in ql) else "🥗 Sugar & fried foods avoid panni fruits, veggies, millets saapidunga!"
            st.session_state.chat.append({"role": "assistant", "msg": ans})
            st.rerun()

    elif menu == "🎮 Kids & Youth Quiz":
        st.title("🎮 Fun Health Quiz")
        st.metric("🏆 Points", f"{st.session_state.quiz_score} Pts")
        q1 = st.radio("1. Human body-la ethana percent water iruku?", ["20%", "60%", "95%"])
        if st.button("Check Answer 1"):
            if q1 == "60%":
                st.session_state.quiz_score += 10
                st.balloons()
                st.success("🎉 Correct! +10 Points!")
            else:
                st.error("❌ Wrong! Answer is 60%.")
        q2 = st.radio("2. Eyes-ku entha Vitamin romba mukkiyam?", ["Vitamin A (Carrot)", "Vitamin D", "Vitamin K"])
        if st.button("Check Answer 2"):
            if q2 == "Vitamin A (Carrot)":
                st.session_state.quiz_score += 10
                st.balloons()
                st.success("🎉 Super! +10 Points!")
            else:
                st.error("❌ Wrong! Vitamin A (Carrot) thaan best.")

    elif menu == "💧 Water & Elders Care":
        st.title("💧 Hydration & Elders Care")
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🥤 Water Tracker (Goal: 8)")
            st.progress(min(st.session_state.water_count / 8, 1.0))
            st.write(f"Today: **{st.session_state.water_count} / 8 Glasses**")
            if st.button("➕ Drink 1 Glass"):
                st.session_state.water_count += 1
                st.rerun()
        with c2:
            st.subheader("👴👵 Elders Vitals Check")
            bp = st.number_input("Systolic BP", 80, 220, 120)
            sg = st.number_input("Fasting Sugar", 50, 350, 95)
            if st.button("Check Vitals"):
                if bp > 140 or sg > 126:
                    st.error("⚠️ Vitals high-aa iruku. Doctor advice eduthukonga.")
                else:
                    st.success("✅ BP & Sugar normal range-la iruku!")

    elif menu == "🤖 AI Symptom Checker":
        st.title("🤖 Smart AI Symptom Triage")
        sym = st.multiselect("Select Symptoms:", ["Frequent Urination", "Excessive Thirst", "Chest Pain", "Shortness of Breath", "High Fever", "Cough", "Skin Lump"])
        if st.button("🔍 Analyze Symptoms", type="primary"):
            if not sym:
                st.warning("Select a symptom.")
            elif "Chest Pain" in sym or "Shortness of Breath" in sym:
                st.error("🚨 Cardiac Alert: Consult a **Cardiologist**.")
            elif "Frequent Urination" in sym or "Excessive Thirst" in sym:
                st.warning("⚠️ Metabolic Alert: Consult an **Endocrinologist**.")
            elif "Skin Lump" in sym:
                st.warning("⚠️ Oncology Alert: Consult an **Oncologist**.")
            else:
                st.success("✅ General Viral Indication: Rest well & consult a **Physician**.")

    elif menu == "🩺 Clinical Disease Lab":
        st.title("🩺 Clinical Multi-Disease AI Lab")
        t = st.selectbox("Choose Test:", ["Diabetes Prediction", "Heart Disease Prediction", "Breast Cancer Prediction"])
        if t == "Diabetes Prediction":
            c1, c2, c3 = st.columns(3)
            preg = c1.number_input("Pregnancies", 0, 20, 1)
            skin = c1.number_input("Skin Thickness", 0, 100, 20)
            dpf = c1.number_input("Pedigree", 0.0, 3.0, 0.50)
            gluc = c2.number_input("Glucose", 0, 300, 110)
            ins = c2.number_input("Insulin", 0, 900, 80)
            age = c2.number_input("Age", 1, 120, 30)
            bp = c3.number_input("Blood Pressure", 0, 200, 72)
            bmi = c3.number_input("BMI", 0.0, 70.0, 24.5)
            if st.button("✨ Predict Diabetes", type="primary"):
                df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
                if d_mod.predict(df)[0] == 1:
                    st.error("⚠️ High Risk: Diabetic Indicators Detected")
                else:
                    st.success("✅ Low Risk: Normal Glucose Profile")
        elif t == "Heart Disease Prediction":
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
                if h_mod.predict(df)[0] == 1:
                    st.error("⚠️ High Risk: Potential Cardiac Risk")
                else:
                    st.success("✅ Low Risk: Healthy Heart Parameters")
        elif t == "Breast Cancer Prediction":
            c1, c2 = st.columns(2)
            rad = c1.number_input("Mean Radius", 5.0, 35.0, 14.0)
            tex = c1.number_input("Mean Texture", 5.0, 45.0, 19.0)
            per = c1.number_input("Mean Perimeter", 40.0, 200.0, 90.0)
            area = c2.number_input("Mean Area", 100.0, 2600.0, 600.0)
            smo = c2.number_input("Mean Smoothness", 0.01, 0.30, 0.09)
            if st.button("✨ Predict Tumor", type="primary"):
                                df = pd.DataFrame([{"mean radius": rad, "mean texture": tex, "mean perimeter": per, "mean area": area, "mean smoothness": smo}])
                if c_mod.predict(df)[0] == 0:
                    st.error("⚠️ Malignant (High Risk)")
                else:
                    st.success("✅ Benign (Safe)")

    elif menu == "📊 Wellness & BMI Score":
        st.title("📊 AI Lifestyle & Wellness Score")
        c1, c2 = st.columns(2)
        h = c1.number_input("Height (cm)", 100, 230, 165)
        w = c1.number_input("Weight (kg)", 30, 200, 62)
        sl = c2.slider("Daily Sleep (Hours)", 3, 12, 7)
        wa = c2.slider("Water Intake (Glasses)", 1, 15, 8)
        if st.button("⚡ Calculate Score", type="primary"):
            bmi = w / ((h / 100) ** 2)
            sc = 60 + (20 if 18.5 <= bmi <= 24.9 else 0) + (10 if sl >= 7 else 0) + (10 if wa >= 7 else 0)
            ca, cb = st.columns(2)
            ca.metric("Your BMI", f"{bmi:.1f} kg/m²")
            cb.metric("AI Wellness Score", f"{sc} / 100")
            if sc >= 85:
                st.success("🌟 Excellent Health!")
            else:
                st.info("👍 Good Health!")

