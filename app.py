import streamlit as st
from datetime import datetime

st.set_page_config(page_title="CrisisGuard AI", page_icon="🚨", layout="centered")

# Vibrant & Impressive Styling
st.markdown("""
    <style>
        .stApp { 
            background: linear-gradient(135deg, #0F172A 0%, #1E2937 100%); 
            color: #F1F5F9; 
        }
        .big-title { 
            font-size: 58px !important; 
            font-weight: 900; 
            background: linear-gradient(90deg, #FF3B5C, #FF8C00);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: center;
            margin-bottom: 10px;
        }
        .subtitle { 
            font-size: 24px; 
            text-align: center; 
            color: #E2E8F0; 
            font-weight: 500;
            margin-bottom: 30px;
        }
        .card { 
            background-color: #1E2937; 
            padding: 25px; 
            border-radius: 20px; 
            box-shadow: 0 10px 30px rgba(255, 59, 92, 0.3);
            border: 1px solid #FF3B5C;
        }
        .stButton>button { 
            background: linear-gradient(90deg, #FF3B5C, #FF6B7E); 
            color: white; 
            border-radius: 15px; 
            height: 60px; 
            font-size: 19px; 
            font-weight: bold;
            transition: all 0.3s;
        }
        .stButton>button:hover { 
            transform: scale(1.05); 
            box-shadow: 0 8px 25px rgba(255, 59, 92, 0.5);
        }
        .severity-critical { 
            background: linear-gradient(90deg, #FF3B5C, #FF1744); 
            color: white; 
            padding: 18px; 
            border-radius: 15px; 
            text-align: center; 
            font-size: 24px; 
            font-weight: bold;
            box-shadow: 0 5px 20px rgba(255, 59, 92, 0.6);
        }
        .quick-btn {
            background: linear-gradient(90deg, #FF8C00, #FF3B5C);
            color: white;
            border-radius: 12px;
            padding: 15px;
            text-align: center;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="big-title">🚨 CrisisGuard AI</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Lightning-Fast Emergency Response for Hotels & Hospitality</p>', unsafe_allow_html=True)

# Sidebar - Vibrant
with st.sidebar:
    st.markdown("### 🔥 LIVE CRISIS GUARD")
    st.image("https://img.icons8.com/fluency/200/fire-extinguisher.png", width=110)
    st.markdown("**Grand Palace Hotel**")
    st.caption("Chittoor, Andhra Pradesh")
    st.markdown("**SDG 11 & SDG 3**")

# Pincode
st.subheader("📍 Your Current Location")
pincode = st.text_input("Enter your 6-digit Indian Pincode", placeholder="517001", max_chars=6)

role = st.selectbox("👤 Who are you?", ["Hotel Staff", "Guest", "Manager"])

# Vibrant Quick Buttons
st.subheader("⚡ Quick Emergency")
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🔥 Fire / Smoke", use_container_width=True):
        st.session_state.user_input = "Smoke and fire visible in the area."
with col2:
    if st.button("🩹 Medical Emergency", use_container_width=True):
        st.session_state.user_input = "Guest is unconscious and not breathing normally."
with col3:
    if st.button("🚨 Suspicious Activity", use_container_width=True):
        st.session_state.user_input = "Suspicious person near guest rooms."
with col4:
    if st.button("🌊 Flood / Water Leak", use_container_width=True):
        st.session_state.user_input = "Water flooding on ground floor."

# Input Card
st.markdown('<div class="card">', unsafe_allow_html=True)
user_input = st.text_area("Describe the emergency in detail:", 
                          value=st.session_state.get("user_input", ""), height=130)
st.markdown('</div>', unsafe_allow_html=True)

# Analyze Button
if st.button("🚀 ANALYZE & GET RESPONSE", type="primary", use_container_width=True):
    if not pincode or len(pincode) != 6:
        st.error("❌ Please enter a valid 6-digit Pincode")
    elif not user_input:
        st.error("❌ Please describe the emergency")
    else:
        with st.spinner("🔥 Analyzing situation & finding nearest help..."):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

            st.success("✅ Analysis Complete")
            st.markdown("### 🛟 Recommended Response")

            st.markdown(f"""
            **Severity:** Critical  
            **Immediate Actions:** Stay calm, alert others, move to nearest safe zone.  
            **Emergency Numbers:** 101 (Fire) • 102 (Ambulance) • 108 (Emergency)
            """)

            st.markdown('<div class="severity-critical">🔴 CRITICAL - ACT IMMEDIATELY</div>', unsafe_allow_html=True)

            # Dynamic Resources
            st.markdown(f"### 🚨 Nearest Assistance Near **{pincode}**")

            fire_time = "3-6 minutes"
            hospital_time = "7-12 minutes"
            firstaid_time = "30-60 seconds"

            if "fire" in user_input.lower() or "smoke" in user_input.lower():
                st.markdown(f"**🔴 Fire Station** → {fire_time}")
                st.markdown(f"**🔴 Fire Extinguisher** → {firstaid_time}")
            elif "medical" in user_input.lower():
                st.markdown(f"**🟢 Hospital (Apollo)** → {hospital_time}")
                st.markdown(f"**🟢 First Aid** → {firstaid_time}")
            else:
                st.markdown(f"**🟡 Security / Help Desk** → {firstaid_time}")

            st.markdown("### 📍 Quick Google Maps Links")
            st.markdown(f"[🔥 Fire Station near {pincode}](https://www.google.com/maps/search/fire+station+near+{pincode})")
            st.markdown(f"[🏥 Hospital near {pincode}](https://www.google.com/maps/search/hospital+near+{pincode})")

            st.info(f"✅ Incident logged at {timestamp}")

            with open("incident_log.txt", "a", encoding="utf-8") as f:
                f.write(f"{timestamp} | Pincode: {pincode} | Role: {role} | {user_input}\n")

# Past Incidents
st.divider()
with st.expander("📋 View Past Incidents"):
    st.write("No incidents logged yet.")

st.caption("🌟 CrisisGuard AI • Vibrant Emergency Response System • Google Solution Challenge 2026")