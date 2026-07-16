import streamlit as st

st.set_page_config(layout="wide")
st.title("🛡️ Comprehensive Cow & Calf Care")

st.markdown("""
### GAUSNEH Care Protocol
Managing cattle requires consistency and attention to detail. Below are the daily actions and special precautions for calves.
""")

col1, col2 = st.columns(2)

with col1:
    st.info("### ☀️ Daily Health Actions")
    st.markdown("""
    1.  **Water Check**: Clean the troughs every morning. Ensure water is cool and fresh.
    2.  **Feeding**: Provide balanced fodder (Dry + Green). Add mineral mixtures for lactating cows.
    3.  **Hygiene**: Wash the cattle stall every morning and evening. Avoid damp floors to prevent mastitis.
    4.  **Body Check**: Look for any skin nodules, wounds, or ticks.
    5.  **Activity Audit**: Check the GAUSNEH Dashboard for any 'Resting' alerts.
    """)

with col2:
    st.success("### 👶 Special Calf Care")
    st.markdown("""
    *   **Colostrum**: Ensure the calf receives mother's first milk within 30-60 mins of birth.
    *   **Warmth**: Keep calves in a dry, draft-free area. Use bedding (straw) in winters.
    *   **Bottle/Pail Feeding**: If mother is unavailable, ensure sterilization of all equipment.
    *   **Monitor in Video**: If the 'Monitor' page flags a calf as 'Resting' for > 2 hours, check for fever or diarrhea.
    *   **Precautions**: Keep calves away from older cattle for the first 2 weeks to prevent infection.
    """)

st.markdown("---")
st.subheader("🚨 Emergency Reporting")
with st.expander("Report an immediate health emergency"):
    with st.form("emergency_report"):
        cow_id = st.text_input("Cow/Calf ID (if known)")
        nature = st.selectbox("Issue Nature", ["Severe Injury", "Not Breathing Properly", "Prolonged Lying Down", "High Fever", "Other"])
        details = st.text_area("Additional Details")
        submitted = st.form_submit_button("📢 SEND URGENT ALERT")
        
        if submitted:
            st.error(f"ALERT SENT: Emergency reported for {cow_id}. Please check the 'Nearby Vets' page for immediate contact!")

st.success("Healthy cow = Healthy farm 🌾")
