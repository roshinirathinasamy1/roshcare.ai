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
    st.session_state.chat = [{"role": "assistant", "msg": "Vanakkam! Naan RoshCare AI Buddy. Health doubt kelunga!"}]

if not st.session_state.logged_in:
    c1, c2, c3 = st.columns([1, 1.3, 1])
    with c2:
        st.title("💠 RoshCare AI")
        st.caption("Kids, Youth & Elders — Smart AI Health App")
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
                    st.error("Invalid! Demo: rosh / 1234")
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
    menu = st.sidebar.radio("✨ Explore:", ["🔥 Feed & AI Chat", "🎮 Health Quiz", "💧 Water & Elders", "🩺 Disease Lab", "📊 Wellness Score"])
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

    if menu == "🔥 Feed & AI Chat":
        st.title("🔥 Daily Health Feed & AI Buddy")
        tips = ["🥗 Saapadu munnadi 1 glass water kudicha digestion super-aa irukum!", "👀 Screen paakum pothu 20 mins-ku oru thadava 20 feet thooram paarunga.", "🧠 Daily 7-8 hours thoonguna memory power 40% athigamaagum!"]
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
            ans = "🌡️ Rest edunga, warm water kudunga. 2 naal mela fever iruntha Doctor paarunga." if "fever" in q.lower() else "🥗 Sugar & fried foods avoid panni fruits, veggies, millets saapidunga!"
            st.session_state.chat.append({"role": "assistant", "msg": ans})
            st.rerun()

    elif menu == "🎮 Health Quiz":
        st.title("🎮 Fun Health Quiz")
        st.metric("🏆 Points", f"{st.session_state.quiz_score} Pts")
        q1 = st.radio("Human body-la ethana percent water iruku?", ["20%", "60%", "95%"])
        if st.button("Check Answer"):
            if q1 == "60%":
                st.session_state.quiz_score += 10
                st.balloons()
                st.success("🎉 Correct! +10 Points!")
            else:
                st.error("❌ Wrong! Answer is 60%.")

    elif menu == "💧 Water & Elders":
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

        elif menu == "🩺 Disease Lab":
        st.title("🩺 Clinical Multi-Disease AI Lab")
        pn = st.text_input("Patient Name", value=st.session_state.current_user)
        t = st.selectbox("Choose Test:", ["Diabetes", "Heart Disease", "Breast Cancer"])
        if t == "Diabetes":
            c1, c2 = st.columns(2)
            preg = c1.number_input("Pregnancies", 0, 20, 1)
            gluc = c1.number_input("Glucose", 0, 300, 110)
            bp = c1.number_input("Blood Pressure", 0, 200, 72)
            skin = c1.number_input("Skin Thickness", 0, 100, 20)
            ins = c2.number_input("Insulin", 0, 900, 80)
            bmi = c2.number_input("BMI", 0.0, 70.0, 24.5)
            dpf = c2.number_input("Pedigree", 0.0, 3.0, 0.50)
            age = c2.number_input("Age", 1, 120, 30)
            if st.button("✨ Predict Diabetes", type="primary"):
                df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
                res = "High Risk (Diabetic)" if d_mod.predict(df)[0] == 1 else "Low Risk (Normal)"
                if "High" in res:
                    st.error(f"⚠️ {res}")
                else:
                    st.success(f"✅ {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI REPORT\nPatient: {pn}\nTest: Diabetes\nGlucose: {gluc} | BP: {bp} | BMI: {bmi}\nResult: {res}", f"{pn}_Diabetes.txt")
        elif t == "Heart Disease":
            c1, c2 = st.columns(2)
            age = c1.number_input("Age", 1, 120, 45)
            sex = c1.selectbox("Gender", [1, 0], format_func=lambda x: "Male" if x == 1 else "Female")
            cp = c1.selectbox("Chest Pain (0-3)", [0, 1, 2, 3])
            bp = c1.number_input("Resting BP", 50, 250, 120)
            chol = c2.number_input("Cholesterol", 100, 600, 200)
            fbs = c2.selectbox("Fasting Sugar > 120", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
            hr = c2.number_input("Max Heart Rate", 50, 250, 150)
            exang = c2.selectbox("Exercise Angina", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
            if st.button("✨ Predict Heart", type="primary"):
                df = pd.DataFrame([{"age": age, "sex": sex, "cp": cp, "trestbps": bp, "chol": chol, "fbs": fbs, "thalach": hr, "exang": exang}])
                res = "High Risk (Cardiac)" if h_mod.predict(df)[0] == 1 else "Low Risk (Healthy)"
                if "High" in res:
                    st.error(f"⚠️ {res}")
                else:
                    st.success(f"✅ {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI REPORT\nPatient: {pn}\nTest: Heart Disease\nBP: {bp} | Cholesterol: {chol}\nResult: {res}", f"{pn}_Heart.txt")
        elif t == "Breast Cancer":
            c1, c2 = st.columns(2)
            rad = c1.number_input("Mean Radius", 5.0, 35.0, 14.0)
            tex = c1.number_input("Mean Texture", 5.0, 45.0, 19.0)
            per = c1.number_input("Mean Perimeter", 40.0, 200.0, 90.0)
            area = c2.number_input("Mean Area", 100.0, 2600.0, 600.0)
            smo = c2.number_input("Mean Smoothness", 0.01, 0.30, 0.09)
            if st.button("✨ Predict Tumor", type="primary"):
                df = pd.DataFrame([{"mean radius": rad, "mean texture": tex, "mean perimeter": per, "mean area": area, "mean smoothness": smo}])
                res = "Malignant (High Risk)" if c_mod.predict(df)[0] == 0 else "Benign (Safe)"
                if "Malignant" in res:
                    st.error(f"⚠️ {res}")
                else:
                    st.success(f"✅ {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI REPORT\nPatient: {pn}\nTest: Breast Cancer\nRadius: {rad} | Area: {area}\nResult: {res}", f"{pn}_Oncology.txt")


    elif menu == "📊 Wellness Score":
        st.title("📊 AI Wellness Score")
        h = st.number_input("Height (cm)", 100, 230, 165)
        w = st.number_input("Weight (kg)", 30, 200, 62)
        sl = st.slider("Daily Sleep (Hours)", 3, 12, 7)
        if st.button("⚡ Calculate Score", type="primary"):
            bmi = w / ((h / 100) ** 2)
            sc = 70 + (20 if 18.5 <= bmi <= 24.9 else 0) + (10 if sl >= 7 else 0)
            st.metric("AI Wellness Score", f"{sc} / 100")
            if sc >= 85:
                st.success("🌟 Excellent Health!")
            else:
                st.info("👍 Good Health!")
