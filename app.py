import streamlit as st
import pandas as pd
import pickle
import random

st.set_page_config(page_title="RoshCare AI | Smart Health", page_icon="💠", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #f0f7ff 0%, #e6f4f1 100%); }
.hero { background: linear-gradient(90deg, #0f4c81 0%, #008080 100%); padding: 22px; border-radius: 15px; color: white; text-align: center; margin-bottom: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
.hero h1 { color: white; margin: 0; font-size: 2rem; }
.hero p { color: #e0f2f1; margin: 5px 0 0 0; }
.card { background: white; padding: 18px; border-radius: 14px; box-shadow: 0 4px 12px rgba(0,0,0,0.06); border-left: 5px solid #008080; margin-bottom: 15px; }
</style>
""", unsafe_allow_html=True)

if "users_db" not in st.session_state:
    st.session_state.users_db = {"rosh": {"password": "1234", "name": "Rosh"}}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = ""
if "water" not in st.session_state:
    st.session_state.water = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "q_idx" not in st.session_state:
    st.session_state.q_idx = 0
if "chat" not in st.session_state:
    st.session_state.chat = [{"role": "assistant", "msg": "Hello! I am RoshCare AI Buddy. Ask me any health question!"}]

QUIZ_BANK = [
    ("What percentage of the human body is water?", ["20%", "60%", "95%"], "60%", "About 60% of the human body is water; drink 8 glasses daily."),
    ("Which vitamin is essential for healthy eyesight?", ["Vitamin A (Carrots)", "Vitamin K", "Vitamin B12"], "Vitamin A (Carrots)", "Vitamin A found in carrots and greens protects vision."),
    ("Which vitamin do we get from morning sunlight?", ["Vitamin C", "Vitamin D", "Vitamin E"], "Vitamin D", "Sunlight helps your body produce Vitamin D for strong bones."),
    ("How many hours of sleep does an adult need daily?", ["3-4 Hours", "7-8 Hours", "14 Hours"], "7-8 Hours", "7-8 hours of quality sleep boosts memory and heart health."),
    ("Which mineral keeps bones and teeth strong?", ["Calcium (Milk, Ragi)", "Sugar", "Sodium"], "Calcium (Milk, Ragi)", "Dairy products and finger millet (ragi) are rich in calcium."),
    ("Which vitamin boosts immunity against colds?", ["Vitamin C (Citrus, Amla)", "Vitamin K", "Iron"], "Vitamin C (Citrus, Amla)", "Amla, oranges, and lemons strengthen your immune system."),
    ("How many minutes of daily walking protects the heart?", ["5 Minutes", "30 Minutes", "None"], "30 Minutes", "A brisk 30-minute daily walk cuts heart disease risk significantly."),
    ("What is the 20-20-20 rule for eye protection?", ["Look 20ft away for 20s every 20m", "Blink 20 times", "Sleep 20 mins"], "Look 20ft away for 20s every 20m", "This rule prevents digital eye strain from screens.")
]

if not st.session_state.logged_in:
    c1, c2, c3 = st.columns([1, 1.3, 1])
    with c2:
        st.markdown('<div class="hero"><h1>💠 RoshCare AI</h1><p>Smart Multi-Disease & Family Wellness Portal</p></div>', unsafe_allow_html=True)
        t1, t2 = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t1:
            u = st.text_input("Username", key="lu")
            p = st.text_input("Password", type="password", key="lp")
            if st.button("Login to RoshCare AI", type="primary", use_container_width=True):
                uc = u.strip().lower()
                if uc in st.session_state.users_db and st.session_state.users_db[uc]["password"] == p:
                    st.session_state.logged_in = True
                    st.session_state.current_user = st.session_state.users_db[uc]["name"]
                    st.rerun()
                else:
                    st.error("Invalid credentials! Demo: rosh / 1234")
            st.info("Demo Login: **rosh** / **1234**")
        with t2:
            nn = st.text_input("Full Name")
            nu = st.text_input("Choose Username")
            npw = st.text_input("Create Password", type="password")
            if st.button("Create Account", type="primary", use_container_width=True):
                ur = nu.strip().lower()
                if not nn.strip() or not ur or len(npw) < 4:
                    st.warning("Fill all fields (Password min 4 characters).")
                elif ur in st.session_state.users_db:
                    st.error("Username already exists!")
                else:
                    st.session_state.users_db[ur] = {"password": npw, "name": nn.strip()}
                    st.session_state.logged_in = True
                    st.session_state.current_user = nn.strip()
                    st.rerun()
else:
    d_mod = pickle.load(open("diabetes_model.sav", "rb"))
    h_mod = pickle.load(open("heart_model.sav", "rb"))
    c_mod = pickle.load(open("cancer_model.sav", "rb"))

    st.sidebar.markdown("## 💠 RoshCare AI")
    st.sidebar.success(f"👋 Welcome, **{st.session_state.current_user}**!")
    menu = st.sidebar.radio("✨ Explore:", ["🎮 Infinite Health Quiz", "🔥 Daily Feed & AI Chat", "💧 Water & Elders Care", "🩺 Clinical Disease Lab", "📊 Wellness & BMI Score"])
    st.sidebar.divider()
    st.sidebar.caption("Developed by Rosh | All-Age Health Suite")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

    st.markdown('<div class="hero"><h1>💠 RoshCare AI — Intelligent Health Suite</h1><p>Complete AI Healthcare & Wellness Companion for Kids, Youth & Elders</p></div>', unsafe_allow_html=True)

    if menu == "🎮 Infinite Health Quiz":
        c1, c2 = st.columns([3, 1])
        c1.subheader("🎮 Infinite Health & Brain Trivia")
        c2.metric("🏆 Your Score", f"{st.session_state.score} Pts")
        q_text, opts, ans, fact = QUIZ_BANK[st.session_state.q_idx % len(QUIZ_BANK)]
        st.markdown(f'<div class="card"><h4>Question #{st.session_state.q_idx + 1}: {q_text}</h4></div>', unsafe_allow_html=True)
        choice = st.radio("Choose your answer:", opts, key=f"q_{st.session_state.q_idx}")
        b1, b2 = st.columns(2)
        if b1.button("✅ Check Answer", type="primary"):
            if choice == ans:
                st.session_state.score += 10
                st.balloons()
                st.success(f"🎉 Correct! +10 Points! ({fact})")
            else:
                st.error(f"❌ Wrong! Correct answer: **{ans}**. ({fact})")
        if b2.button("➡️ Next Question"):
            st.session_state.q_idx += 1
            st.rerun()

    elif menu == "🔥 Daily Feed & AI Chat":
        st.subheader("🔥 Daily Health Feed & AI Buddy")
        tips = ["🥗 Drink 1 glass of water 30 minutes before meals for better digestion!", "🧠 Getting 7-8 hours of sleep boosts memory retention by 40%!", "🍋 Warm water with lemon in the morning helps hydrate and refresh your body."]
        st.markdown(f'<div class="card">{random.choice(tips)}</div>', unsafe_allow_html=True)
        if st.button("🔄 Next Health Tip"):
            st.rerun()
        st.divider()
        for c in st.session_state.chat:
            with st.chat_message(c["role"]):
                st.write(c["msg"])
        q = st.chat_input("Ask about fever, diet, sleep, stress, sugar...")
        if q:
            st.session_state.chat.append({"role": "user", "msg": q})
            ql = q.lower()
            if "fever" in ql or "cold" in ql:
                ans = "🌡️ Rest well and stay hydrated with warm fluids. Consult a doctor if fever lasts over 2 days."
            elif "diet" in ql or "weight" in ql:
                ans = "🥗 Cut down on refined sugar and fried foods. Eat more fruits, vegetables, proteins, and millets."
            else:
                ans = "💡 Follow a balanced diet, drink 8 glasses of water, walk 30 mins daily, and sleep 7+ hours!"
            st.session_state.chat.append({"role": "assistant", "msg": ans})
            st.rerun()

    elif menu == "💧 Water & Elders Care":
        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="card"><h4>🥤 Daily Water Tracker (Goal: 8 Glasses)</h4></div>', unsafe_allow_html=True)
            st.progress(min(st.session_state.water / 8, 1.0))
            st.write(f"Today's Intake: **{st.session_state.water} / 8 Glasses**")
            if st.button("➕ Drink 1 Glass"):
                st.session_state.water += 1
                st.rerun()
        with c2:
            st.markdown('<div class="card"><h4>👴👵 Elders Quick Vitals Check</h4></div>', unsafe_allow_html=True)
            bp = st.number_input("Systolic BP (Top Number)", 80, 220, 120)
            sg = st.number_input("Fasting Blood Sugar (mg/dL)", 50, 350, 95)
            if st.button("Check Vitals"):
                if bp > 140 or sg > 126:
                    st.error("⚠️ Vitals are elevated. Please consult a doctor.")
                else:
                    st.success("✅ BP and Blood Sugar are within normal range!")

    elif menu == "🩺 Clinical Disease Lab":
        st.subheader("🩺 Clinical Multi-Disease AI Lab")
        pn = st.text_input("Patient Name", value=st.session_state.current_user)
        t = st.selectbox("Select Diagnostic Test:", ["Diabetes Prediction", "Heart Disease Prediction", "Breast Cancer Prediction"])
        if t == "Diabetes Prediction":
            c1, c2 = st.columns(2)
            preg = c1.number_input("Pregnancies", 0, 20, 1)
            gluc = c1.number_input("Glucose Level", 0, 300, 110)
            bp = c1.number_input("Blood Pressure", 0, 200, 72)
            skin = c1.number_input("Skin Thickness", 0, 100, 20)
            ins = c2.number_input("Insulin Level", 0, 900, 80)
            bmi = c2.number_input("BMI Value", 0.0, 70.0, 24.5)
            dpf = c2.number_input("Diabetes Pedigree", 0.0, 3.0, 0.50)
            age = c2.number_input("Age", 1, 120, 30)
            if st.button("✨ Predict Diabetes", type="primary"):
                                df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
                res = "High Risk (Diabetic)" if d_mod.predict(df)[0] == 1 else "Low Risk (Normal)"
                if "High" in res:
                    st.error(f"⚠️ Result: {res}")
                else:
                    st.success(f"✅ Result: {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI REPORT\nPatient: {pn}\nTest: Diabetes\nGlucose: {gluc} | BP: {bp}\nResult: {res}", f"{pn}_Diabetes.txt")
        elif t == "Heart Disease Prediction":
            c1, c2 = st.columns(2)
            age = c1.number_input("Age", 1, 120, 45)
            sex = c1.selectbox("Gender", [1, 0], format_func=lambda x: "Male" if x == 1 else "Female")
            cp = c1.selectbox("Chest Pain Type (0-3)", [0, 1, 2, 3])
            bp = c1.number_input("Resting BP", 50, 250, 120)
            chol = c2.number_input("Cholesterol", 100, 600, 200)
            fbs = c2.selectbox("Fasting Sugar > 120", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
            hr = c2.number_input("Max Heart Rate", 50, 250, 150)
            exang = c2.selectbox("Exercise Angina", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
            if st.button("✨ Predict Heart Risk", type="primary"):
                df = pd.DataFrame([{"age": age, "sex": sex, "cp": cp, "trestbps": bp, "chol": chol, "fbs": fbs, "thalach": hr, "exang": exang}])
                res = "High Risk (Cardiac)" if h_mod.predict(df)[0] == 1 else "Low Risk (Healthy)"
                if "High" in res:
                    st.error(f"⚠️ Result: {res}")
                else:
                    st.success(f"✅ Result: {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI REPORT\nPatient: {pn}\nTest: Heart Disease\nBP: {bp} | Cholesterol: {chol}\nResult: {res}", f"{pn}_Heart.txt")
        elif t == "Breast Cancer Prediction":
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
                    st.error(f"⚠️ Result: {res}")
                else:
                    st.success(f"✅ Result: {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI REPORT\nPatient: {pn}\nTest: Breast Cancer\nRadius: {rad} | Area: {area}\nResult: {res}", f"{pn}_Oncology.txt")

    elif menu == "📊 Wellness & BMI Score":
        st.subheader("📊 AI Lifestyle & Wellness Score")
        c1, c2 = st.columns(2)
        h = c1.number_input("Height (cm)", 100, 230, 165)
        w = c1.number_input("Weight (kg)", 30, 200, 62)
        sl = c2.slider("Daily Sleep (Hours)", 3, 12, 7)
        if st.button("⚡ Calculate Score", type="primary"):
            bmi = w / ((h / 100) ** 2)
            sc = 70 + (20 if 18.5 <= bmi <= 24.9 else 0) + (10 if sl >= 7 else 0)
            ca, cb = st.columns(2)
            ca.metric("Your BMI", f"{bmi:.1f} kg/m²")
            cb.metric("AI Wellness Score", f"{sc} / 100")
            if sc >= 85:
                st.success("🌟 Excellent Health! Keep up your great lifestyle.")
            else:
                st.info("👍 Good Health! Maintain 7+ hours sleep and balanced nutrition.")

