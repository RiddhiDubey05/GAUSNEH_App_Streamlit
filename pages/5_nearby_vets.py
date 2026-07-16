import streamlit as st
from streamlit_js_eval import get_geolocation
import pandas as pd

st.set_page_config(layout="wide")

st.title("🚑 Nearby Trusted Cow Vets")

st.markdown("""
Locate emergency veterinary help near your current location.

GAUSNEH uses your browser location to help you find trusted bovine specialists.
""")

# ----------------------------
# Get Browser Location
# ----------------------------

location = get_geolocation()

# Uncomment for debugging
# st.write(location)

lat = None
lon = None

if isinstance(location, dict):

    # Sometimes returned directly
    if "latitude" in location and "longitude" in location:
        lat = location["latitude"]
        lon = location["longitude"]

    # Sometimes returned inside coords
    elif "coords" in location:
        coords = location["coords"]

        lat = coords.get("latitude")
        lon = coords.get("longitude")

# ----------------------------
# Mock Vet Data
# ----------------------------

vets_data = [
    {
        "Name": "Dr. Ramesh Kumar",
        "Specialty": "Bovine Surgeon",
        "Phone": "+91 9876543210",
        "Rating": "4.9/5",
        "Distance": 1.2,
    },
    {
        "Name": "VetsForCows Clinic",
        "Specialty": "Emergency Care",
        "Phone": "+91 9123456789",
        "Rating": "4.7/5",
        "Distance": 3.5,
    },
    {
        "Name": "Dr. Sunita Sharma",
        "Specialty": "Calf Specialist",
        "Phone": "+91 9988776655",
        "Rating": "4.8/5",
        "Distance": 5.1,
    },
    {
        "Name": "Goshala Vet Services",
        "Specialty": "General Health",
        "Phone": "+91 9000011111",
        "Rating": "4.5/5",
        "Distance": 7.8,
    },
    {
        "Name": "Livestock Care Center",
        "Specialty": "Skin Diseases",
        "Phone": "+91 8888877777",
        "Rating": "4.6/5",
        "Distance": 10.2,
    },
]

# ----------------------------
# Display
# ----------------------------

if lat is not None and lon is not None:

    st.success(
        f"📍 Location detected!\n\nLatitude: {lat:.4f} | Longitude: {lon:.4f}"
    )

    df = pd.DataFrame(vets_data)

    for _, vet in df.iterrows():

        with st.container():

            col1, col2, col3 = st.columns([2, 2, 1])

            with col1:
                st.markdown(f"### 👨‍⚕️ {vet['Name']}")
                st.caption(vet["Specialty"])

            with col2:
                st.write(f"📞 {vet['Phone']}")
                st.write(f"⭐ {vet['Rating']}")

            with col3:
                st.metric("Distance", f"{vet['Distance']} km")

            st.divider()

else:

    st.info("📍 Click **Allow** when your browser asks for location permission.")

    st.warning(
        "Location is not available yet. Please allow location access and refresh the page."
    )

    st.subheader("Trusted Veterinary Specialists")

    st.table(pd.DataFrame(vets_data).drop(columns=["Distance"]))

st.markdown("---")

st.subheader("🚑 Emergency Transport")

st.error("24×7 Cow Emergency Helpline: 1800-GAU-HELP")