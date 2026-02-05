import streamlit as st
import requests

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Customer Segmentation System",
    page_icon="🛍️",
    layout="centered"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>

/* Remove default header/footer */
header[data-testid="stHeader"] {background: transparent;}
footer {visibility: hidden;}

/* Background image */
.stApp {
    background:
        linear-gradient(rgba(10, 20, 40, 0.75), rgba(10, 20, 40, 0.75)),
        url("https://images.unsplash.com/photo-1607082350899-7e105aa886ae");
    background-size: cover;
    background-position: center;
    color: #eaf4ff;
    font-family: 'Segoe UI', sans-serif;
}

/* Main container cards */
.card {
    background-color: rgba(255, 255, 255, 0.95);
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.25);
    color: #1f2937;
}

/* Title section */
.title {
    text-align: center;
    font-size: 34px;
    font-weight: 700;
    color: #38bdf8;
}

.subtitle {
    text-align: center;
    font-size: 16px;
    color: #cfe9ff;
    margin-bottom: 20px;
}

/* Section heading */
.section {
    font-size: 22px;
    font-weight: 600;
    color: #2563eb;
    margin-bottom: 15px;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(90deg, #38bdf8, #2563eb);
    color: white;
    font-size: 18px;
    font-weight: 600;
    padding: 12px 24px;
    border-radius: 30px;
    border: none;
    width: 100%;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #2563eb, #38bdf8);
    transform: scale(1.02);
}

/* Result badges */
.badge {
    display: inline-block;
    padding: 10px 18px;
    border-radius: 20px;
    font-weight: 600;
    margin-bottom: 10px;
}

.cluster {
    background-color: #fde68a;
    color: #92400e;
}

.segment {
    background-color: #c7d2fe;
    color: #1e3a8a;
}

/* Offer box */
.offer {
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: white;
    padding: 18px;
    border-radius: 16px;
    font-size: 17px;
    margin-top: 12px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown("<div class='title'>🛍️ Customer Segmentation System</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>AI-powered customer insights & personalized offers</div>", unsafe_allow_html=True)

# ---------------- Input Card ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("<div class='section'>📋 Customer Details</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 18, 80, 30)
    gender = st.selectbox("Gender", ["M", "F"])
    income = st.number_input("Annual Income (₹)", 100000, 3000000, 500000)
    monthly = st.number_input("Monthly Purchases", 1, 30, 8)

with col2:
    spent = st.number_input("Total Spent Last Year (₹)", 10000, 2000000, 200000)
    aov = st.number_input("Average Order Value (₹)", 500, 20000, 2500)
    app_time = st.number_input("App Usage (minutes/day)", 5, 300, 60)
    discount = st.selectbox("Discount Usage", ["Low", "Medium", "High"])
    time = st.selectbox("Preferred Shopping Time", ["Day", "Night"])

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Prediction ----------------
if st.button("🔮 Predict Customer Segment"):
    payload = {
        "Age": age,
        "Gender": gender,
        "AnnualIncome": income,
        "TotalSpent": spent,
        "MonthlyPurchases": monthly,
        "AvgOrderValue": aov,
        "AppTimeMinutes": app_time,
        "DiscountUsage": discount,
        "PreferredShoppingTime": time
    }

    response = requests.post("http://127.0.0.1:8000/predict", json=payload)

    if response.status_code == 200:
        result = response.json()

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='section'>📊 Prediction Result</div>", unsafe_allow_html=True)

        st.markdown(
            f"<div class='badge cluster'>🧠 Cluster: {result['cluster']}</div>",
            unsafe_allow_html=True
        )
        st.markdown(
            f"<div class='badge segment'>👤 {result['customer_segment']}</div>",
            unsafe_allow_html=True
        )
        st.markdown(
            f"<div class='offer'>🎁 <b>Recommended Offer</b><br>{result['recommended_offer']}</div>",
            unsafe_allow_html=True
        )

        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.error("❌ Backend not reachable")