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
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [{"role": "assistant", "msg": "Vanakkam! Naan unga RoshCare AI Health Buddy. Enna health doubt irunthaalum kelunga!"}]

if not st.session_state.logged_in:
    c1, c2, c3 = st.columns([1, 1.3, 1])
    with c2:
        st.title("💠 RoshCare AI")
        st.caption("For Kids, Youth & Elders — Smart AI Health Companion")
        st.divider()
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
            st.info("Demo Login -> Username: **rosh** | Password: **1234**")
        with t2:
            nn = st.text_input("Full Name")
            nu = st.text_input("Choose Username")
            npw = st.text_input("Create Password", type="password")
            if st.button("Join RoshCare AI", type="primary", use_container_width=True):
                ur = nu.strip().lower()
                if not nn.strip() or not ur or len(npw) < 4:
                    st.warning("Fill all fields (Password min 4 chars).")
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
    menu = st.sidebar.radio(
        "✨ Explore Features:",
        [
            "🔥 Daily Health Feed & AI Chat",
            "🎮 Kids & Youth Health Quiz",
            "💧 Water & Elders Care",
            "🤖 AI Symptom Checker",
            "🩺 Clinical Disease Lab",
            "📊 Wellness & BMI Score"
        ]
    )
    st.sidebar.divider()
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

    if menu == "🔥 Daily Health Feed & AI Chat":
        st.title("🔥 Daily Health Feed & AI Buddy")
        tips = [
            "🥗 **Nutrition Hack:** Saapadu munnadi 1 glass thanni kudicha digestion super-aa irukum!",
            "👀 **Eye Rule (20-20-20):** Screen paakum pothu ovvoru 20 mins-kum 20 feet thooram 20 seconds paarunga.",
            "🧠 **Brain Boost:** Daily 7-8 hours thoonguna memory power 40% athigamaagum!",
            "❤️ **Heart Care:** Daily 30 mins brisk walking pannale heart disease risk paathi-aa kuraiyum.",
            "🍋 **Immunity Shot:** Morning warm water-la lemon + honey kudicha body detox aagum."
        ]
        st.info(random.choice(tips))
        if st.button("🔄 Next Health Tip"):
            st.rerun()

        st.divider()
        st.subheader("💬 Ask RoshCare AI Buddy")
        for c in st.session_state.chat_history:
            with st.chat_message(c["role"]):
                st.write(c["msg"])

        user_q = st.chat_input("Ask about fever, diet, sleep, stress, sugar...")
        if user_q:
            st.session_state.chat_history.append({"role": "user", "msg": user_q})
            q = user_q.lower()
            if "fever" in q or "cold" in q:
                ans = "🌡️ Rest edunga, warm water & soup kudunga. 2 naal-ku mela fever iruntha Doctor-a paarunga."
            elif "diet" in q or "weight" in q:
                ans = "🥗 Sugar & fried foods avoid pannunga. Fruits, sundal, eggs, green veggies eduthukonga."
            elif "sleep" in q or "stress" in q:
                ans = "😴 Thoongurathuku 1 hour munnadi phone-a off pannidunga. Deep breathing 5 mins pannunga."
            elif "sugar" in q or "diabetes" in q:
                ans = "🩸 White rice kammi panni millets (ragi, kambu) saapidunga. Daily walking romba mukkiyam!"
            else:
                ans = "💡 Balanced food, 8 glasses water, 7 hours sleep follow pannunga. Specific test-ku Clinical Lab paarunga!"
            st.session_state.chat_history.append({"role": "assistant", "msg": ans})
            st.rerun()

    elif menu == "🎮 Kids & Youth Health Quiz":
        st.title("🎮 Fun Health & Brain Quiz")
        st.metric("🏆 Your Total Points", f"{st.session_state.quiz_score} Pts")
        st.divider()
        q1 = st.radio("1. Human body-la ethana percent water iruku?", ["20%", "60%", "95%"])
        if st.button("Check Answer 1"):
            if q1 == "60%":
                st.session_state.quiz_score += 10
                st.balloons()
                st.success("🎉 Correct! +10 Points!")
            else:
                st.error("❌ Wrong! Correct answer is 60%.")

        q2 = st.radio("2. Eyes healthy-aa irukka entha Vitamin romba mukkiyam?", ["Vitamin A (Carrot)", "Vitamin D", "Vitamin K"])
        if st.button("Check Answer 2"):
            if q2 == "Vitamin A (Carrot)":
                st.session_state.quiz_score += 10
                st.balloons()
                st.success("🎉 Super! +10 Points!")
            else:
                st.error("❌ Wrong! Carrot-la irukura Vitamin A thaan best.")

    elif menu == "💧 Water & Elders Care":
        st.title("💧 Daily Hydration & Elders Care")
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🥤 Water Tracker (Goal: 8 Glasses)")
            st.progress(min(st.session_state.water_count / 8, 1.0))
            st.write(f"Today: **{st.session_state.water_count} / 8 Glasses**")
            if st.button("➕ Drink 1 Glass Water"):
                st.session_state.water_count += 1
                st.rerun()
        with c2:
            st.subheader("👴👵 Elders Quick Vitals Check")
            sys_bp = st.number_input("Systolic BP (Top Number)", 80, 220, 120)
            sugar_fast = st.number_input("Fasting Sugar (mg/dL)", 50, 350, 95)
            if st.button("Check Vitals Status"):
                if sys_bp > 140 or sugar_fast > 126:
                    st.error("⚠️ Vitals konjam high-aa iruku. Doctor advice eduthukonga.")
                else:
                    st.success("✅ BP & Sugar normal range-la iruku! Stay healthy.")

    elif menu == "🤖 AI Symptom Checker":
        st.title("🤖 Smart AI Symptom Triage")
        sym = st.multiselect("Select Symptoms:", ["Frequent Urination", "Excessive Thirst", "Chest Pain", "Shortness of Breath", "High Fever", "Cough", "Skin Lump"])
        if st.button("🔍 Analyze Symptoms", type="primary"):
            if not sym:
                st.warning("Select at least one symptom.")
            elif "Chest Pain" in sym or "Shortness of Breath" in sym:
                st.error("🚨 Cardiac Alert: Consult a **Cardiologist** immediately.")
            elif "Frequent Urination" in sym or "Excessive Thirst" in sym:
                st.warning("⚠️ Metabolic Alert: Consult an **Endocrinologist**.")
            elif "Skin Lump" in sym:
                st.warning("⚠️ Oncology Alert: Consult an **Oncologist**.")
            else:
                st.success("✅ General Viral Indication: Rest well & consult a **Physician**.")

    elif menu == "🩺 Clinical Disease Lab":
        st.title("🩺 Clinical Multi-Disease AI Lab")
        test_type = st.selectbox("Choose Clinical Test:", ["Diabetes Prediction", "Heart Disease Prediction", "Breast Cancer Prediction"])

        if test_type == "Diabetes Prediction":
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
                if pred == 1:
                    st.error("⚠️ High Risk: Diabetic Indicators Detected")
                else:
                    st.success("✅ Low Risk: Normal Glucose Profile")

        elif test_type == "Heart Disease Prediction":
            c1, c2, c3 = st.columns(3)
            age = c1.number_input("Age", 1, 120, 45)
            bp = c1.number_input("Resting BP", 50, 250, 120)
            hr = c1.number_input("Max Heart Rate", 50, 250, 150)
