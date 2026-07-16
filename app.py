import streamlit as st

# PAGE CONFIG 
st.set_page_config(
    page_title="GAUSNEH – Smart Cattle Monitoring",
    layout="wide"
)

# CSS STYLING 
st.markdown("""
<style>
body {
    background-color: #F9FBE7;
}
.card {
    padding: 20px;
    border-radius: 15px;
    background-color: white;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    text-align: center;
    height: 100%;
}
.card h3 {
    color: #2E7D32;
}
.card p {
    color: #263238;
    font-size: 14px;
}
.hero {
    background: linear-gradient(135deg, #2E7D32, #66BB6A);
    padding: 40px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 40px;
}
button {
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

#  LOGIN PAGE 
def login():
    st.markdown("<h1 style='color:#2E7D32;'>🐄 GAUSNEH</h1>", unsafe_allow_html=True)
    st.subheader("Smart Digital Assistant for Cattle Caretakers")

    with st.form("login_form"):
        user = st.text_input("Username")
        pwd = st.text_input("Password", type="password")
        btn = st.form_submit_button("Login")

    if btn:
        if user.strip() and pwd.strip():
            st.session_state.logged_in = True
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Please enter valid details")

#  HOME / DASHBOARD 
def dashboard():
    # HERO
    st.markdown("""
    <div class="hero">
        <h1>🐄 GAUSNEH</h1>
        <h4>Smart • Ethical • Practical Cattle Monitoring</h4>
        <p>Reduce manual effort. Catch early warning signs. Support caretakers.</p>
    </div>
    """, unsafe_allow_html=True)

    # FEATURE ROW 1
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>📹 Live Cow Activity</h3>
            <p>Monitor movement using CCTV/video uploads. Logs activity hourly.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Live Monitor"):
            st.switch_page("pages/1_live_monitor.py")

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🩺 Visible Health Check</h3>
            <p>Upload images to flag visible skin issues (support tool only).</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Check Skin Health"):
            st.switch_page("pages/2_skin_disease.py")

    with col3:
        st.markdown("""
        <div class="card">
            <h3>📊 Activity Dashboard</h3>
            <p>View last 30 days of activity logs for each cow.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("View Activity"):
            st.switch_page("pages/3_activity_Dashboard.py")

    st.markdown("<br>", unsafe_allow_html=True)

    # FEATURE ROW 2
    col4, col5 = st.columns(2)

    with col4:
        st.markdown("""
        <div class="card">
            <h3>📘 Cow & Calf Care Guide</h3>
            <p>Daily actions, calf precautions & emergency reporting.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Care Guide"):
            st.switch_page("pages/4_cow_care.py")

    with col5:
        st.markdown("""
        <div class="card">
            <h3>🚑 Nearby Trusted Vets</h3>
            <p>Find emergency support using your live location.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Find Vets"):
            st.switch_page("pages/5_nearby_vets.py")

#SESSION HANDLING
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    dashboard()
else:
    login()
