import streamlit as st
from api_client import predict_image
from PIL import Image
import time
import requests
import pandas as pd

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="FishScan AI",
    page_icon="🐟",
    layout="wide",
)

# ================= CUSTOM STYLE =================
st.markdown("""
<style>
    .main {
        background-color: #f5f7fa;
    }
    h1, h2, h3 {
        color: #0a3d62;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 30px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        font-weight: bold;
    }
    .report-box {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.title("🐟 FishScan AI")
st.sidebar.markdown("### AI Powered Fish Diagnosis System")
st.sidebar.markdown("---")
st.sidebar.info("Upload fish image to detect species & health condition.")

# ================= TABS =================
tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Home",
    "🐠 Species",
    "🦠 Health",
    "📘 About Project"
])

# =====================================================
# ===================== HOME TAB ======================
# =====================================================
with tab1:

    st.title("🐟 FishScan AI")
    st.subheader("Smart Fish Species & Health Detection System")

    st.markdown("---")

    uploaded_file = st.file_uploader(
        "📤 Upload Fish Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:

        col1, col2 = st.columns(2)

        with col1:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_container_width=True)

        uploaded_file.seek(0)

        with col2:
            with st.spinner("🔍 Analyzing Image..."):
                time.sleep(1)
                result = predict_image(uploaded_file)

            if "error" in result:
                st.error(result["error"])
            else:
                st.success("Prediction Completed ✅")

                st.markdown("### 📋 Diagnosis Report")

                st.markdown('<div class="report-box">', unsafe_allow_html=True)

                # Species
                st.write(f"🐠 **Species:** {result['species']}")
                st.progress(int(result['species_confidence']))
                st.caption(f"Confidence: {result['species_confidence']:.2f}%")

                st.markdown("---")

                # Health
                st.write(f"🦠 **Health Condition:** {result['health']}")
                st.progress(int(result['health_confidence']))
                st.caption(f"Confidence: {result['health_confidence']:.2f}%")

                st.markdown("</div>", unsafe_allow_html=True)

                # Risk Indicator
                st.markdown("### 🚨 Risk Level")

                if result['health_confidence'] > 80:
                    st.error("⚠️ High Risk Detected")
                elif result['health_confidence'] > 60:
                    st.warning("⚠️ Moderate Risk")
                else:
                    st.success("✅ Healthy Fish")

    st.markdown("---")
    st.caption("© 2026 FishScan AI | Bharathiar University Project")

# =====================================================
# =================== SPECIES TAB =====================
# =====================================================
with tab2:

    st.title("🐠 Species Database")

    if st.button("🔄 Load Species Data"):

        try:
            response = requests.get("http://127.0.0.1:8000/api/v1/species")

            if response.status_code == 200:
                data = response.json()

                if data:
                    df = pd.DataFrame(data)
                    st.dataframe(df, use_container_width=True)
                else:
                    st.info("No species available.")
            else:
                st.error("Failed to fetch data.")

        except Exception as e:
            st.error(f"API Error: {e}")

# =====================================================
# =================== HEALTH TAB ======================
# =====================================================
with tab3:

    st.title("🦠 Health Conditions Database")

    if st.button("🔄 Load Health Data"):

        try:
            response = requests.get("http://127.0.0.1:8000/api/v1/health_conditions")

            if response.status_code == 200:
                data = response.json()

                if data:
                    df = pd.DataFrame(data)
                    st.dataframe(df, use_container_width=True)
                else:
                    st.info("No health conditions available.")
            else:
                st.error("Failed to fetch data.")

        except Exception as e:
            st.error(f"API Error: {e}")

# =====================================================
# =================== ABOUT TAB =======================
# =====================================================
with tab4:

    st.title("📘 About Project")

    st.markdown("""
### 🎓 Project Details

**Project Title:** FishScan AI  
**University:** Bharathiar University  
**Technology Used:**  
- Python  
- Deep Learning (Transfer Learning)  
- FastAPI  
- Streamlit  
- REST API  

---

### 🎯 Objective

- Identify Fish Species using AI  
- Detect Fish Health Conditions  
- Help Aquaculture Monitoring  
- Support Fish Farmers with Smart Diagnosis  

---

### 🚀 Features

✔ Image-based Prediction  
✔ Species Classification  
✔ Disease Detection  
✔ Confidence Score  
✔ Risk Level Indicator  
✔ Database Integration  

---

### 👨‍💻 Developed By

Your Name Here  
Department of AL/ML Engineering  
Bharathiar University
""")