import streamlit as st
import numpy as np
import joblib

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Mushroom Class Predictor",
    page_icon="🍄",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------
model = joblib.load("mushroom_model.pkl")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
body {
    background-color: #020617;
}
.card {
    background-color: #020617;
    padding: 35px;
    border-radius: 16px;
    box-shadow: 0px 0px 25px rgba(168,85,247,0.35);
}
.title {
    text-align: center;
    font-size: 36px;
    color: #a855f7;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #c4b5fd;
    margin-bottom: 25px;
}
.result-safe {
    color: #22c55e;
    font-size: 26px;
    text-align: center;
    font-weight: bold;
}
.result-poison {
    color: #ef4444;
    font-size: 26px;
    text-align: center;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- UI ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("<div class='title'>🍄 Mushroom Class Predictor</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Predict if a mushroom is edible or poisonous</div>", unsafe_allow_html=True)

# ---------------- INPUTS ----------------
cap_diameter = st.number_input("Cap Diameter", min_value=0.0, value=5.0)
cap_shape = st.number_input("Cap Shape (encoded)", min_value=0, value=0)
gill_attachment = st.number_input("Gill Attachment (encoded)", min_value=0, value=0)
gill_color = st.number_input("Gill Color (encoded)", min_value=0, value=0)
stem_height = st.number_input("Stem Height", min_value=0.0, value=5.0)
stem_width = st.number_input("Stem Width", min_value=0.0, value=1.0)
stem_color = st.number_input("Stem Color (encoded)", min_value=0, value=0)
season = st.number_input("Season (encoded)", min_value=0, value=0)

# ---------------- PREDICTION ----------------
if st.button("🔮 Predict Mushroom Class"):
    input_data = np.array([[
        cap_diameter,
        cap_shape,
        gill_attachment,
        gill_color,
        stem_height,
        stem_width,
        stem_color,
        season
    ]])

    prediction = model.predict(input_data)[0]

    if str(prediction).lower() in ["edible", "0"]:
        st.markdown("<div class='result-safe'>✅ Edible Mushroom</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='result-poison'>☠️ Poisonous Mushroom</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
