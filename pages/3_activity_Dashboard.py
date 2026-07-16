import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime, timedelta

st.set_page_config(layout="wide")
st.title("📊 30-Day Comprehensive Activity Dashboard")

DATA_FILE = "data/activity_log.csv"

if not os.path.exists(DATA_FILE):
    st.error("No activity data records found. Please run the monitor first.")
    st.stop()

# Load Data
df = pd.read_csv(DATA_FILE)
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Filter for last 30 days
thirty_days_ago = datetime.now() - timedelta(days=30)
df = df[df["timestamp"] >= thirty_days_ago]

# Layout
col1, col2 = st.columns([1, 3])

with col1:
    st.markdown("### 🔍 Filters")
    selected_user = st.selectbox("Filter by User/Caretaker:", ["All"] + list(df["user"].unique()))
    selected_cow = st.selectbox("Filter by Cow ID:", ["All"] + list(df["cow_id"].unique()))

    if selected_user != "All":
        df = df[df["user"] == selected_user]
    if selected_cow != "All":
        df = df[df["cow_id"] == selected_cow]

    st.metric("Total Logs", len(df))
    st.metric("Unique Cows", df["cow_id"].nunique())

with col2:
    st.markdown("### 📈 Activity Trends")
    # Hourly activity count
    df['hour'] = df['timestamp'].dt.hour
    fig = px.histogram(df, x="hour", color="activity", barmode="group", 
                       title="Activity Distribution by Hour of Day",
                       labels={"hour": "Hour of Day (24h)", "count": "Frequency"})
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# User Activity Feed
st.subheader("📝 Activity Update Feed (30-Day Window)")
st.dataframe(df.sort_values(by="timestamp", ascending=False), use_container_width=True)

# Detailed Cow Analysis
st.subheader("🐄 Detailed Cow Behavior")
c1, c2 = st.columns(2)

with c1:
    # Most active users
    user_counts = df["user"].value_counts().reset_index()
    user_counts.columns = ["User", "Logs"]
    fig2 = px.pie(user_counts, values="Logs", names="User", title="Log Contributions by User")
    st.plotly_chart(fig2, use_container_width=True)

with c2:
    # Activity split
    act_counts = df["activity"].value_counts().reset_index()
    act_counts.columns = ["Activity", "Count"]
    fig3 = px.bar(act_counts, x="Activity", y="Count", color="Activity", title="Overall Activity Breakdown")
    st.plotly_chart(fig3, use_container_width=True)

# Health Alerts Section
st.markdown("---")
st.subheader("🚨 Behavioral Alerts")
# Logic: If a cow has 'Resting' as the last 5 logs, flag it.
recent_logs = df.sort_values(by="timestamp").groupby("cow_id").tail(5)
resting_cows = recent_logs.groupby("cow_id").filter(lambda x: (x["activity"] == "Resting").all())["cow_id"].unique()

if len(resting_cows) > 0:
    for cow in resting_cows:
        st.warning(f"⚠️ {cow} has been resting for an extended period. Immediate health check recommended.")
else:
    st.success("✅ No abnormal resting patterns detected in recent logs.")
