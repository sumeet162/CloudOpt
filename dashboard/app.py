import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "cleaned_resources.csv"

st.set_page_config(
    page_title="CloudOpt",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ CloudOpt")
st.subheader("AI-Powered Cloud Cost Optimization Platform")
st.caption("Cloud infrastructure cost monitoring and optimization")

df = pd.read_csv(DATA_FILE)

idle = df[
    (df["cpu_avg_percent"] < 5) &
    (df["memory_avg_percent"] < 15) &
    (df["last_used_days_ago"] >= 7)
]

total_cost = df["estimated_monthly_cost_usd"].sum()
potential_savings = idle["estimated_monthly_cost_usd"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Monthly Cost", f"${total_cost:,.2f}")
c2.metric("Potential Savings", f"${potential_savings:,.2f}")
c3.metric("Idle Candidates", len(idle))
c4.metric("Total Resources", len(df))

st.divider()

st.header("Cloud Cost Analysis")

left, right = st.columns(2)

with left:
    environment_cost = df.groupby("environment")[
        "estimated_monthly_cost_usd"
    ].sum().reset_index()

    fig = px.bar(
        environment_cost,
        x="environment",
        y="estimated_monthly_cost_usd",
        title="Cost by Environment",
        labels={
            "environment": "Environment",
            "estimated_monthly_cost_usd": "Monthly Cost ($)"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    region_cost = df.groupby("region")[
        "estimated_monthly_cost_usd"
    ].sum().reset_index()

    fig = px.pie(
        region_cost,
        names="region",
        values="estimated_monthly_cost_usd",
        title="Cost Distribution by AWS Region"
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.header("Idle Resource Detection")
st.dataframe(
    idle[
        [
            "resource_id",
            "region",
            "environment",
            "cpu_avg_percent",
            "memory_avg_percent",
            "estimated_monthly_cost_usd"
        ]
    ],
    use_container_width=True
)

st.header("Optimization Recommendations")

for _, resource in idle.iterrows():
    st.warning(
        f"Review {resource['resource_id']} in "
        f"{resource['region']}: low utilization detected. "
        f"Estimated monthly cost: "
        f"${resource['estimated_monthly_cost_usd']:.2f}"
    )

st.caption(
    "Note: Recommendations are based on simulated sample data. "
    "Verify workload requirements before stopping resources."
)
st.subheader("📊 Resource-wise Monthly Cost")

fig = px.bar(
    df,
    x="resource_id",
    y="estimated_monthly_cost_usd",
    color="environment",
    title="Monthly Cost by Cloud Resource",
    labels={
        "resource_id": "Resource ID",
        "estimated_monthly_cost_usd": "Monthly Cost ($)"
    }
)

st.plotly_chart(fig, use_container_width=True)

st.header("💡 Cloud Cost Optimization Recommendations")

idle_resources = df[df["recommendation"] == "IDLE_CANDIDATE"]
total_savings = idle_resources["estimated_monthly_cost_usd"].sum()

col1, col2 = st.columns(2)

col1.metric("Monthly Potential Savings", f"${total_savings:.2f}")
col2.metric("Yearly Potential Savings", f"${total_savings * 12:.2f}")

for _, resource in idle_resources.iterrows():

    st.subheader(f"Resource: {resource['resource_id']}")

    st.write(f"Provider: {resource['provider']}")
    st.write(f"Region: {resource['region']}")
    st.write(f"Environment: {resource['environment']}")
    st.write(f"CPU Usage: {resource['cpu_avg_percent']}%")
    st.write(f"Memory Usage: {resource['memory_avg_percent']}%")
    st.write(f"Last Used: {resource['last_used_days_ago']} days ago")

    cost = resource["estimated_monthly_cost_usd"]

    st.success(f"Potential Monthly Savings: ${cost:.2f}")

    st.info("Suggested Action: Review this resource for possible shutdown or downsizing.")

    st.divider()
    st.subheader("📥 Download Optimization Report")

report = idle_resources.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=report,
    file_name="CloudOpt_Optimization_Report.csv",
    mime="text/csv"
)
