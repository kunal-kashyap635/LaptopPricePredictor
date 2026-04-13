import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Page config
st.set_page_config(page_title="Laptop Price Predictor", layout="wide")

# Custom CSS - Clean & Beautiful
st.markdown(
    """
    <style>
    /* Clean white background */
    .stApp {
        background-color: #f8f9fa;
    }
    
    /* Main container */
    .main-header {
        text-align: center;
        padding: 2rem 0 1rem 0;
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        color: #1a1a2e;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }
    
    .main-header p {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    
    /* Card styling - clean and subtle */
    .card {
        background: white;
        padding: 1.5rem;
        border-radius: 16px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        border: 1px solid #e9ecef;
        margin-bottom: 1rem;
    }
    
    .card h3 {
        color: #1a1a2e;
        font-size: 1.2rem;
        margin-bottom: 1.2rem;
        font-weight: 500;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #f0f0f0;
    }
    
    /* Button styling */
    .stButton > button {
        background: #1a1a2e;
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-size: 1rem;
        font-weight: 500;
        width: 100%;
        transition: all 0.2s ease;
        margin-top: 1rem;
    }
    
    .stButton > button:hover {
        background: #2d2d44;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    /* Input labels */
    .stSelectbox label, .stNumberInput label, .stSlider label {
        color: #495057 !important;
        font-weight: 500;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Input fields */
    .stSelectbox > div > div, .stNumberInput > div > div {
        background: white;
        border: 1px solid #dee2e6;
        border-radius: 10px;
    }
    
    /* Slider */
    .stSlider div[data-baseweb="slider"] {
        background: #e9ecef;
    }
    
    .stSlider div[role="slider"] {
        background: #1a1a2e !important;
    }
    
    /* Result card */
    .result-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        margin-top: 2rem;
    }
    
    .result-label {
        color: rgba(255,255,255,0.7);
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0.5rem;
    }
    
    .result-price {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    .result-price small {
        font-size: 1rem;
        font-weight: 400;
    }
    
    /* Divider */
    hr {
        margin: 1rem 0;
        border: none;
        border-top: 1px solid #e9ecef;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Load model & data
pipe = pickle.load(open("model/laptop_price_model.pkl", "rb"))
df = pd.read_csv("data/processed/clean_laptop_data.csv")

# Header
st.markdown(
    """
    <div class="main-header">
        <h1>💻 Laptop Price Predictor</h1>
        <p>Enter laptop specifications to get estimated price</p>
    </div>
""",
    unsafe_allow_html=True,
)

# Layout
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown(
        '<div class="card"><h3>📋 Basic Specifications</h3>', unsafe_allow_html=True
    )
    company = st.selectbox("BRAND", df["Company"].unique())
    typename = st.selectbox("TYPE", df["TypeName"].unique())
    ram = st.selectbox(
        "RAM", [2, 4, 6, 8, 12, 16, 24, 32, 64], format_func=lambda x: f"{x} GB"
    )
    weight = st.number_input("WEIGHT (KG) ", 0.5, 5.0, 2.0)
    touchscreen = st.selectbox("TOUCHSCREEN", ["No", "Yes"])
    ips = st.selectbox("IPS DISPLAY", ["No", "Yes"])
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown(
        '<div class="card"><h3>⚙️ Advanced Specifications</h3>', unsafe_allow_html=True
    )
    screen_size = st.slider("SCREEN SIZE", 10.0, 18.0, 13.0, format="%.1f inch")
    resolution = st.selectbox(
        "RESOLUTION",
        [
            "1920x1080",
            "1366x768",
            "1600x900",
            "3840x2160",
            "3200x1800",
            "2880x1800",
            "2560x1600",
            "2560x1440",
            "2304x1440",
        ],
    )
    cpu = st.selectbox("PROCESSOR", df["Cpu brand"].unique())
    hdd = st.selectbox(
        "HDD STORAGE",
        [0, 128, 256, 512, 1024, 2048],
        format_func=lambda x: f"{x} GB" if x > 0 else "None",
    )
    ssd = st.selectbox(
        "SSD STORAGE",
        [0, 8, 128, 256, 512, 1024],
        format_func=lambda x: f"{x} GB" if x > 0 else "None",
    )
    gpu = st.selectbox("GRAPHICS", df["Gpu brand"].unique())
    os = st.selectbox("OPERATING SYSTEM", df["os"].unique())
    st.markdown("</div>", unsafe_allow_html=True)

# Predict button
if st.button("💰 Predict Price", use_container_width=True):

    touchscreen = 1 if touchscreen == "Yes" else 0
    ips = 1 if ips == "Yes" else 0

    X_res = int(resolution.split("x")[0])
    Y_res = int(resolution.split("x")[1])
    ppi = ((X_res**2 + Y_res**2) ** 0.5) / screen_size

    query = pd.DataFrame(
        [
            {
                "Company": company,
                "TypeName": typename,
                "Ram": ram,
                "Weight": weight,
                "Touchscreen": touchscreen,
                "Ips": ips,
                "ppi": ppi,
                "Cpu brand": cpu,
                "HDD": hdd,
                "SSD": ssd,
                "Gpu brand": gpu,
                "os": os,
            }
        ]
    )

    pred = pipe.predict(query)[0]
    price = np.expm1(pred)

    # Result
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-label">Estimated Price</div>
            <div class="result-price">
                ₹ {int(price):,}
            </div>
            <div style="color: rgba(255,255,255,0.5); font-size: 0.8rem; margin-top: 1rem;">
                Based on your specifications
            </div>
        </div>
    """,
        unsafe_allow_html=True,
    )
