import streamlit as st
from datetime import datetime

st.set_page_config(page_title="CrisisGuard AI", page_icon="🚨", layout="centered")

st.title("🚨 CrisisGuard AI")
st.markdown("### Rapid Emergency Response for Hotels & Hospitality")
st.markdown("Describe the situation or upload a photo — get instant AI-powered guidance.")

# Unique Feature: Role Selection
role = st.selectbox(
    "Who are you? (This helps give personalized guidance)",
    ["Hotel Staff", "Guest", "Manager"],
    index=0
)

# Quick Emergency Buttons
st.subheader("Quick Emergency")
col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("🔥 Fire / Smoke", use_container_width=True):
        st.session_state.user_input = "Smoke and possible fire detected in the hotel area."
with col2:
    if st.button("🩹 Medical Emergency", use_container_width=True):
        st.session_state.user_input = "A guest is unconscious and having difficulty breathing."
with col3:
    if st.button("🚨 Suspicious Activity", use_container_width=True):
        st.session_state.user_input = "Suspicious person acting strangely near guest rooms."
with col4:
    if st.button("🌊 Flood / Water Leak", use_container_width=True):
        st.session_state.user_input = "Water is flooding the ground floor of the hotel."

# Text Input
user_input = st.text_area(
    "Describe the emergency in detail (or use quick buttons above):",
    value=st.session_state.get("user_input", ""),
    height=100
)

# Photo Upload (kept for looks, not used in demo)
uploaded_file = st.file_uploader(
    "Upload a photo of the situation (optional but powerful)",
    type=["jpg", "jpeg", "png"]
)

# Analyze Button - Demo Mode
if st.button("🚀 Analyze & Get Response", type="primary"):
    if not user_input and not uploaded_file:
        st.error("Please describe the situation or use a quick button.")
    else:
        with st.spinner("Analyzing situation..."):
            # Demo responses based on keywords
            input_text = (user_input or "").lower()
            
            if "fire" in input_text or "smoke" in input_text:
                response = f"""
**Severity:** Critical  
**Immediate Actions for {role}:**

- Stay calm and alert others nearby
- Activate the nearest fire alarm
- Evacuate guests using the nearest emergency exit
- Do **not** use elevators
- Call **101 (Fire)** immediately

**For Staff:** Coordinate with security and front desk. Guide guests to assembly point.
**For Guests:** Follow staff instructions and move to safe zone.
**For Manager:** Activate emergency protocol and prepare incident report.
"""
            elif "medical" in input_text or "unconscious" in input_text or "breathing" in input_text:
                response = f"""
**Severity:** High  
**Immediate Actions for {role}:**

- Check if the person is breathing
- Call **102 (Ambulance)** or **108 (Emergency)** immediately
- If trained, start CPR if no breathing/pulse
- Do not move the person unless necessary

**For Staff:** Bring first aid kit and AED if available. Clear the area.
**For Guests:** Stay back and let staff handle.
**For Manager:** Inform family and prepare medical history if known.
"""
            elif "suspicious" in input_text:
                response = f"""
**Severity:** Medium  
**Immediate Actions for {role}:**

- Do **not** confront the person
- Call **100 (Police)** and report location
- Note down description of the person
- Monitor from safe distance

**For Staff:** Inform security immediately.
**For Guests:** Move to your room and lock the door.
**For Manager:** Review CCTV if available.
"""
            elif "flood" in input_text or "water" in input_text:
                response = f"""
**Severity:** High  
**Immediate Actions for {role}:**

- Move to higher floor immediately
- Avoid using electrical appliances
- Call **101 (Fire)** or **108 (Emergency)** for rescue
- Turn off main power if safe

**For Staff:** Help guests move upstairs. Block flooded areas.
**For Guests:** Follow staff and move quickly.
**For Manager:** Contact building maintenance.
"""
            else:
                response = f"""
**Severity:** Medium  
**Immediate Actions for {role}:**

- Stay calm and assess the situation
- Ensure your own safety first
- Call **108 (Emergency)** or relevant number
- Follow hotel emergency protocol

**Next Steps:**
- Inform front desk or security
- Help others if safe to do so
- Wait for official instructions
"""

            st.success("✅ Analysis Complete")
            st.markdown("### 🛟 Recommended Response")
            st.markdown(response)
            
            # Auto-logging (Unique Feature)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            st.info(f"✅ Incident automatically logged at {timestamp}")
            
            # Save to file
            with open("incident_log.txt", "a", encoding="utf-8") as f:
                f.write(f"\n--- {timestamp} ---\nRole: {role}\nDescription: {user_input}\n\n")

st.caption("CrisisGuard AI • Demo Mode • Role-based Guidance + Auto-logging • Google Solution Challenge 2026 • Rapid Crisis Response")