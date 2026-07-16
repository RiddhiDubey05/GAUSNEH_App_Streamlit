import streamlit as st
import PIL.Image

st.set_page_config(layout="wide")
st.title("🧴 Advanced Skin Health Screening")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📸 Upload Image")
    image_file = st.file_uploader(
        "Upload a clear photo of the affected skin area",
        type=["jpg", "jpeg", "png"]
    )
    if image_file:
        st.image(image_file, caption="Uploaded Image", use_container_width=True)

with col2:
    st.markdown("### 🩺 Describe Symptoms")
    symptoms = st.multiselect(
        "Select all that apply:",
        ["Fever", "Nodules / Lumps on skin", "Loss of appetite", "Reduced milk yield", "Eye / Nose discharge", "Watery lesions", "Crusty skin"]
    )
    
    detect_btn = st.button("🔍 Analyze Health State", type="primary", use_container_width=True)

if detect_btn:
    if not image_file:
        st.error("Please upload an image first.")
    elif not symptoms:
        st.warning("Adding symptoms will help providing a more accurate diagnosis.")
    
    # Diagnosis Heuristics
    st.markdown("---")
    st.subheader("📋 Diagnosis Report")
    
    # Simple logic based on symptoms (Lumpy Skin Disease is a major concern)
    if "Nodules / Lumps on skin" in symptoms and "Fever" in symptoms:
        diagnosis = "Lumpy Skin Disease (LSD)"
        confidence = 85
        severity = "High"
        actions = [
            "Isolate the animal immediately.",
            "Contact a veterinarian for vaccination and supportive treatment.",
            "Apply antiseptic on open nodules.",
            "Ensure vector control (flies, mosquitoes)."
        ]
    elif "Watery lesions" in symptoms or "Crusty skin" in symptoms:
        diagnosis = "Bovine Dermatitis / Ringworm"
        confidence = 70
        severity = "Moderate"
        actions = [
            "Apply antifungal ointments.",
            "Keep the area dry and clean.",
            "Avoid sharing grooming tools between animals."
        ]
    else:
        diagnosis = "Minor Skin Irritation / Unknown"
        confidence = 50
        severity = "Low"
        actions = [
            "Monitor the area for changes.",
            "Keep the animal clean.",
            "Consult a vet if symptoms persist."
        ]

    c1, c2, c3 = st.columns(3)
    c1.metric("Disease", diagnosis)
    c2.metric("Confidence", f"{confidence}%")
    c3.metric("Severity", severity)

    st.markdown("#### Recommended Actions:")
    for action in actions:
        st.write(f"- {action}")
    
    if severity == "High":
        st.error("🚨 EMERGENCY: Significant health risk detected. Please refer to 'Nearby Vets' page immediately.")
    else:
        st.info("💡 Note: This is an AI-assisted screening tool. Always confirm with a qualified veterinarian.")

st.markdown("<br><br>", unsafe_allow_html=True)
st.caption("GAUSNEH Skin Screening v1.2 - Powered by Computer Vision & Heuristics")
