
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AquaGuard",
    page_icon="💧",
    layout="wide"
)

st.title("💧 AquaGuard")
st.subheader("Machine Learning-Based Water Leak Warning System")

st.markdown(
    "Monitoring leak-proximity risk using sensor anomaly data."
)

# Load project data
@st.cache_data
def load_data():
    predictions = pd.read_csv("aquaguard_predictions.csv")
    episodes = pd.read_csv("aquaguard_alert_episodes.csv")

    predictions["timestamp"] = pd.to_datetime(
        predictions["timestamp"]
    )
    episodes["start_time"] = pd.to_datetime(
        episodes["start_time"]
    )
    episodes["end_time"] = pd.to_datetime(
        episodes["end_time"]
    )

    return predictions, episodes

try:
    predictions, episodes = load_data()

    latest = predictions.iloc[-1]

    # Overview metrics
    st.header("System Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Latest Risk Score",
        f"{latest['risk_score'] * 100:.1f}%"
    )

    col2.metric(
        "Current Status",
        "ALERT" if latest["predicted"] == 1 else "NORMAL"
    )

    col3.metric(
        "Total Alert Episodes",
        len(episodes)
    )

    col4.metric(
        "Hours Monitored",
        len(predictions)
    )

    st.divider()

    # Risk timeline
    st.header("Leak-Proximity Risk Timeline")

    chart_data = predictions.set_index("timestamp")[
        ["risk_score"]
    ]

    st.line_chart(chart_data)

    st.caption(
        "Risk scores are model estimates, not confirmed leak probabilities."
    )

    # Prediction distribution
    st.header("Prediction Summary")

    normal_hours = int(
        (predictions["predicted"] == 0).sum()
    )
    alert_hours = int(
        (predictions["predicted"] == 1).sum()
    )

    col1, col2 = st.columns(2)

    col1.metric("Normal Hours", normal_hours)
    col2.metric("Alert Hours", alert_hours)

    # Alert episodes
    st.header("Historical Alert Episodes")

    st.dataframe(
        episodes.sort_values(
            "start_time",
            ascending=False
        ),
        use_container_width=True
    )

    # Detailed hourly records
    st.header("Hourly Prediction Records")

    st.dataframe(
        predictions.sort_values(
            "timestamp",
            ascending=False
        ),
        use_container_width=True
    )

    st.success("AquaGuard dashboard loaded successfully.")

except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")
