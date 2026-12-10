import streamlit as st
import pandas as pd
import numpy as np
import random
from io import BytesIO
from gtts import gTTS
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime, timedelta

st.set_page_config(page_title="RoshCare AI | Super Health Universe", page_icon="💠", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #eef6fc 0%, #e4f3ef 100%); }
.banner { background: linear-gradient(90deg, #0d3b66 0%, #008080 100%); padding: 20px; border-radius: 15px; color: white; text-align: center; margin-bottom: 20px; }
.banner h1 { color: white; margin: 0; font-size: 2rem; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_models():
    np.random.seed(42)
    n = 600
    gluc = np.random.randint(65, 220, n)
    bmi = np.round(np.random.uniform(17.0, 45.0, n), 1)
    age = np.random.randint(20, 80, n)
    bp = np.random.randint(55, 130, n)
    df_d = pd.DataFrame({"Pregnancies": np.random.randint(0, 12, n), "Glucose": gluc, "BloodPressure": bp, "SkinThickness": np.random.randint(10, 50, n), "Insulin": np.random.randint(15, 300, n), "BMI": bmi, "DPF": np.round(np.random.uniform(0.1, 2.0, n), 2), "Age": age})
    y_d = ((gluc >= 140) | ((gluc >= 125) & (bmi >= 30)) | ((bmi >= 35) & (age >= 45))).astype(int)
    d_mod = RandomForestClassifier(n_estimators=60, random_state=42).fit(df_d, y_d)

    h_age = np.random.randint(25, 80, n)
    trestbps = np.random.randint(90, 210, n)
    chol = np.random.randint(120, 420, n)
    cp = np.random.randint(0, 4, n)
    thalach = np.random.randint(70, 205, n)
    df_h = pd.DataFrame({"age": h_age, "sex": np.random.randint(0, 2, n), "cp": cp, "trestbps": trestbps, "chol": chol, "fbs": np.random.randint(0, 2, n), "thalach": thalach, "exang": np.random.randint(0, 2, n)})
    y_h = ((chol >= 240) | (trestbps >= 145) | (cp >= 2) | ((h_age >= 60) & (thalach < 110))).astype(int)
    h_mod = RandomForestClassifier(n_estimators=60, random_state=42).fit(df_h, y_h)

    c = load_breast_cancer()
    cols = ["mean radius", "mean texture", "mean perimeter", "mean area", "mean smoothness"]
    c_mod = RandomForestClassifier(n_estimators=60, random_state=42).fit(pd.DataFrame(c.data, columns=c.feature_names)[cols], c.target)
    return d_mod, h_mod, c_mod

for k, v in [("users", {"rosh": "1234"}), ("user", ""), ("score", 0), ("water", 0), ("diary", []), ("mem_num", random.randint(1000, 9999)), ("q_data", None), ("chat", [("assistant", "Vanakkam! I am RoshCare AI. Ask me any health question!")])]:
    if k not in st.session_state:
        st.session_state[k] = v

def generate_infinite_question():
    bank = [
        ("How many glasses of water should you drink daily?", ["2 Glasses", "8 Glasses", "25 Glasses"], "8 Glasses"),
        ("Which organ pumps blood throughout the body?", ["Lungs", "Heart", "Liver"], "Heart"),
        ("Which vitamin comes from morning sunlight?", ["Vitamin D", "Vitamin C", "Vitamin B12"], "Vitamin D"),
        ("What is the normal human body temperature?", ["37°C (98.6°F)", "50°C", "20°C"], "37°C (98.6°F)"),
        ("Which food is rich in Iron for healthy blood?", ["Spinach & Dates", "Ice Cream", "Soda"], "Spinach & Dates"),
        ("Which vitamin protects your eyes?", ["Vitamin A (Carrots)", "Vitamin K", "Sodium"], "Vitamin A (Carrots)"),
        ("How many hours of sleep do kids & youth need?", ["3 Hours", "8-9 Hours", "16 Hours"], "8-9 Hours"),
        ("Which nutrient builds strong muscles?", ["Protein (Eggs, Dal)", "Refined Sugar", "Trans Fat"], "Protein (Eggs, Dal)")
    ]
    if random.random() < 0.7:
        return random.choice(bank)
    glasses = random.randint(3, 12)
    ml = glasses * 250
    opts = [f"{ml} ml", f"{ml + 500} ml", f"{max(250, ml - 250)} ml"]
    random.shuffle(opts)
    return (f"If 1 glass = 250 ml, how much water is {glasses} glasses?", opts, f"{ml} ml")

if st.session_state.q_data is None:
    st.session_state.q_data = generate_infinite_question()

def get_rank(pts):
    exp = (datetime.now() + timedelta(days=7)).strftime("%d %b %Y")
    if pts >= 50: return f"💎 DIAMOND CHAMPION (Valid till {exp})"
    if pts >= 30: return f"🥇 GOLD MASTER (Valid till {exp})"
    if pts >= 10: return f"🥈 SILVER HERO (Valid till {exp})"
    return "🌱 Rising Star (Score 10+ for Silver Title!)"
if not st.session_state.user:
    _, c2, _ = st.columns([1, 1.3, 1])
    with c2:
        st.markdown('<div class="banner"><h1>💠 RoshCare AI</h1><p>Next-Gen Family Health & AI Games Universe</p></div>', unsafe_allow_html=True)
        st.success(random.choice(["🦸‍♂️ Hero Tip: Drink 8 glasses of water daily!", "🌟 Brain Power: 8 hours of sleep doubles your focus!", "🍎 Health Shield: Eat colorful fruits & millets!"]))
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
            if st.button("Join & Play", type="primary", use_container_width=True):
                if len(nu) >= 2 and len(npw) >= 4 and nu not in st.session_state.users:
                    st.session_state.users[nu] = npw
                    st.session_state.user = nu.capitalize()
                    st.rerun()
                else:
                    st.warning("Min 2 char username & 4 char password.")
else:
    d_mod, h_mod, c_mod = load_models()
    st.sidebar.title("💠 RoshCare AI")
    st.sidebar.success(f"👋 Hi, **{st.session_state.user}**!")
    st.sidebar.info(get_rank(st.session_state.score))
    menu = st.sidebar.radio("✨ Explore:", ["🎮 Kids & Youth Games", "🎙️ AI Doctor & Voice Chat", "💊 Smart Tablet Guide", "👵 Elders Care & Fun", "🩺 Multi-Disease AI Lab", "📔 My Health Diary"])
    st.sidebar.caption("Developed by Rosh")
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.user = ""
        st.rerun()

    st.markdown('<div class="banner"><h1>💠 RoshCare AI — Smart Health Universe</h1></div>', unsafe_allow_html=True)
    st.info(f"🎖️ **Current Title:** {get_rank(st.session_state.score)}")

    if menu == "🎮 Kids & Youth Games":
        st.metric("🏆 Total Champions Points", f"{st.session_state.score} Pts")
        g1, g2 = st.tabs(["♾️ Infinite AI Health Quiz", "🧠 Brain Memory Number Game"])
        with g1:
            qt, opts, ans = st.session_state.q_data
            st.subheader(f"❓ {qt}")
            ch = st.radio("Choose Answer:", opts, key=f"rad_{qt}")
            b1, b2 = st.columns(2)
            if b1.button("✅ Check Answer", type="primary"):
                if ch == ans:
                    st.session_state.score += 10
                    st.balloons()
                    st.success("🎉 Correct! +10 Points!")
                else:
                    st.error(f"❌ Wrong! Correct Answer: {ans}")
            if b2.button("🔄 Generate New Question"):
                st.session_state.q_data = generate_infinite_question()
                st.rerun()
        with g2:
            st.subheader("🧠 Test Your Brain Memory!")
            if st.checkbox("👀 Show Secret Number (Uncheck to hide & guess!)"):
                st.warning(f"Remember this number: **{st.session_state.mem_num}**")
            guess = st.number_input("Type the hidden 4-digit number:", 1000, 9999, 1000)
            if st.button("🎯 Verify Memory"):
                if guess == st.session_state.mem_num:
                    st.session_state.score += 15
                    st.session_state.mem_num = random.randint(1000, 9999)
                    st.balloons()
                    st.success("🔥 Genius Memory! +15 Points! New number generated.")
                else:
                    st.error("❌ Not matching! Peek again and try.")

    elif menu == "🎙️ AI Doctor & Voice Chat":
        for r, m in st.session_state.chat:
            st.chat_message(r).write(m)
        if st.button("🔊 Listen to Last AI Reply"):
            tts = gTTS(st.session_state.chat[-1][1])
            fp = BytesIO()
            tts.write_to_fp(fp)
            st.audio(fp.getvalue(), format="audio/mp3")
        q = st.chat_input("Ask AI Doctor about fever, diet, headache, sleep...")
        if q:
            st.session_state.chat.append(("user", q))
            ql = q.lower()
            if "fever" in ql: ans = "Rest well, drink warm fluids, and consult a General Physician if fever lasts over 2 days."
            elif "headache" in ql: ans = "Drink water, rest your eyes away from screens, and sleep well."
            else: ans = "Eat millets, fruits, green veggies, and walk 30 minutes daily for strong immunity!"
            st.session_state.chat.append(("assistant", ans))
            st.rerun()

    elif menu == "💊 Smart Tablet Guide":
        sym = st.selectbox("Select Symptom:", ["Mild Fever / Body Pain", "Acidity / Gas", "Common Cold / Allergy", "Headache / Stress"])
        if st.button("🔍 Get AI Care & Specialist", type="primary"):
            guide = {"Mild Fever / Body Pain": ("Paracetamol (Consult doctor for exact dose)", "General Physician"), "Acidity / Gas": ("Antacid / Pantoprazole (Before food)", "Gastroenterologist"), "Common Cold / Allergy": ("Cetirizine / Steam Inhalation", "ENT Specialist"), "Headache / Stress": ("Hydration + Rest (Reduce screen time)", "Neurologist")}
            med, doc = guide[sym]
            st.success(f"💊 **Common Care:** {med}")
            st.info(f"👨‍⚕️ **Specialist Doctor:** {doc}")

    elif menu == "👵 Elders Care & Fun":
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🥤 Hydration & Vitals")
            st.progress(min(st.session_state.water / 8, 1.0))
            st.write(f"Water Today: **{st.session_state.water} / 8 Glasses**")
            if st.button("➕ Drink 1 Glass"):
                st.session_state.water += 1
                st.rerun()
            bp = st.number_input("Systolic BP", 80, 220, 120)
            sg = st.number_input("Fasting Sugar", 50, 350, 95)
            if st.button("Check Vitals"):
                if bp > 140 or sg > 126:
                    st.error("⚠️ Vitals High! Please consult a doctor.")
                else:
                    st.success("✅ BP & Sugar Normal!")
        with c2:
            st.subheader("🎭 Elders Brain Riddle & Joke")
            st.info("🧩 **Riddle:** What has hands but cannot clap? -> **A Clock!**")
            st.success("😄 **Joke:** Doctor: 'You need glasses.' Patient: 'I am wearing them!' Doctor: 'Then I need glasses!'")

    elif menu == "🩺 Multi-Disease AI Lab":
        pn = st.text_input("Patient Name", value=st.session_state.user)
        t = st.selectbox("Select Diagnostic Model:", ["Diabetes", "Heart Disease", "Breast Cancer"])
        if t == "Diabetes":
            c1, c2 = st.columns(2)
            preg, gluc = c1.number_input("Pregnancies", 0, 20, 1), c1.number_input("Glucose (Normal <125)", 0, 300, 105)
            bp, skin = c1.number_input("Blood Pressure", 0, 200, 72), c1.number_input("Skin Thickness", 0, 100, 20)
            ins, bmi = c2.number_input("Insulin", 0, 900, 80), c2.number_input("BMI (Normal <25)", 0.0, 70.0, 23.0)
            dpf, age = c2.number_input("Pedigree", 0.0, 3.0, 0.40), c2.number_input("Age", 1, 120, 30)
            if st.button("✨ Predict Diabetes", type="primary"):
                df = pd.DataFrame([{"Pregnancies": preg, "Glucose": gluc, "BloodPressure": bp, "SkinThickness": skin, "Insulin": ins, "BMI": bmi, "DPF": dpf, "Age": age}])
                pred = d_mod.predict(df)[0]
                risk_pct = d_mod.predict_proba(df)[0][1] * 100
                res = "High Risk (Diabetic)" if pred == 1 else "Low Risk (Normal)"
                st.metric("AI Diabetes Risk Probability", f"{risk_pct:.1f}%")
                if pred == 1: st.error(f"⚠️ {res}")
                else: st.success(f"✅ {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Diabetes\nGlucose: {gluc} | BMI: {bmi}\nRisk: {risk_pct:.1f}% ({res})", f"{pn}_Diabetes.txt")
        elif t == "Heart Disease":
            c1, c2 = st.columns(2)
            age, sex = c1.number_input("Age", 1, 120, 40), c1.selectbox("Gender (1=M,0=F)", [1, 0])
            cp, bp = c1.selectbox("Chest Pain (0=None, 1-3=Pain)", [0, 1, 2, 3]), c1.number_input("Resting BP (Normal <130)", 50, 250, 118)
            chol, fbs = c2.number_input("Cholesterol (Normal <200)", 100, 600, 185), c2.selectbox("Sugar>120 (1=Y,0=N)", [0, 1])
            hr, exang = c2.number_input("Max Heart Rate", 50, 250, 155), c2.selectbox("Exercise Angina (1=Y,0=N)", [0, 1])
            if st.button("✨ Predict Heart", type="primary"):
                df = pd.DataFrame([{"age": age, "sex": sex, "cp": cp, "trestbps": bp, "chol": chol, "fbs": fbs, "thalach": hr, "exang": exang}])
                pred = h_mod.predict(df)[0]
                risk_pct = h_mod.predict_proba(df)[0][1] * 100
                res = "High Risk (Cardiac)" if pred == 1 else "Low Risk (Healthy)"
                st.metric("AI Cardiac Risk Probability", f"{risk_pct:.1f}%")
                if pred == 1: st.error(f"⚠️ {res}")
                else: st.success(f"✅ {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Heart\nBP: {bp} | Chol: {chol}\nRisk: {risk_pct:.1f}% ({res})", f"{pn}_Heart.txt")
        elif t == "Breast Cancer":
            c1, c2 = st.columns(2)
            rad, tex = c1.number_input("Mean Radius (Normal ~12)", 5.0, 35.0, 12.0), c1.number_input("Mean Texture", 5.0, 45.0, 18.0)
            per, area = c1.number_input("Mean Perimeter", 40.0, 200.0, 78.0), c2.number_input("Mean Area", 100.0, 2600.0, 450.0)
            smo = c2.number_input("Mean Smoothness", 0.01, 0.30, 0.08)
            if st.button("✨ Predict Tumor", type="primary"):
                df = pd.DataFrame([{"mean radius": rad, "mean texture": tex, "mean perimeter": per, "mean area": area, "mean smoothness": smo}])
                pred = c_mod.predict(df)[0]
                res = "Malignant (High Risk)" if pred == 0 else "Benign (Safe)"
                if pred == 0:
                    st.error(f"⚠️ {res}")
                else:
                    st.success(f"✅ {res}")
                st.download_button("📥 Download Report", f"ROSHCARE AI\nPatient: {pn}\nTest: Oncology\nResult: {res}", f"{pn}_Oncology.txt")

    elif menu == "📔 My Health Diary":
        note = st.text_area("Write today's health feeling, food, or exercise:")
        if st.button("💾 Save Diary Entry", type="primary"):
            if note.strip():
                st.session_state.diary.append({"Date": datetime.now().strftime("%d-%b %H:%M"), "Note": note.strip()})
                st.success("✅ Saved to your personal diary!")
        if st.session_state.diary:
            st.table(pd.DataFrame(st.session_state.diary))
