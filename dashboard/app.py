from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="CloudOpt",
    page_icon="☁️",
    layout="wide"
)

# Load data
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "cleaned_resources.csv"

df = pd.read_csv(DATA_PATH)

# Convert numeric columns
numeric_columns = [
    "cpu_avg_percent",
    "memory_avg_percent",
    "estimated_monthly_cost_usd",
    "last_used_days_ago",
    "running_hours_30d"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Identify idle candidates
idle_resources = df[
    df["recommendation"] == "IDLE_CANDIDATE"
].copy()

total_cost = df["estimated_monthly_cost_usd"].sum()
monthly_savings = idle_resources["estimated_monthly_cost_usd"].sum()
yearly_savings = monthly_savings * 12

# Dashboard heading
st.title("☁️ CloudOpt")
st.subheader("AI-Powered Cloud Cost Optimization Platform")

st.caption(
    "Analyze cloud resources, identify underutilization "
    "and discover potential cost savings."
)

st.info(
    "Demo dashboard using simulated AWS resource data. "
    "All optimization suggestions require manual review."
)

# KPI metrics
st.header("📊 Cloud Cost Analysis")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Monthly Cost", f"${total_cost:,.2f}")
col2.metric("Potential Monthly Savings", f"${monthly_savings:,.2f}")
col3.metric("Idle Resource Candidates", len(idle_resources))
col4.metric("Total Cloud Resources", len(df))

# Savings summary
st.header("💰 Potential Savings Summary")

col1, col2 = st.columns(2)

col1.metric("Monthly Potential Savings", f"${monthly_savings:,.2f}")
col2.metric("Yearly Potential Savings", f"${yearly_savings:,.2f}")

# Environment cost chart
st.header("📈 Cloud Cost Analytics")

col1, col2 = st.columns(2)

with col1:
    env_cost = (
        df.groupby("environment", as_index=False)
        ["estimated_monthly_cost_usd"].sum()
    )

    fig = px.bar(
        env_cost,
        x="environment",
        y="estimated_monthly_cost_usd",
        color="environment",
        title="Cost by Environment",
        labels={
            "environment": "Environment",
            "estimated_monthly_cost_usd": "Monthly Cost ($)"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    region_cost = (
        df.groupby("region", as_index=False)
        ["estimated_monthly_cost_usd"].sum()
    )

    fig = px.pie(
        region_cost,
        names="region",
        values="estimated_monthly_cost_usd",
        title="Cost Distribution by AWS Region"
    )

    st.plotly_chart(fig, use_container_width=True)

# Resource-wise cost chart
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

# CPU and memory analysis
st.subheader("📈 CPU vs Memory Utilization")

fig = px.scatter(
    df,
    x="cpu_avg_percent",
    y="memory_avg_percent",
    color="environment",
    size="estimated_monthly_cost_usd",
    hover_name="resource_id",
    title="Cloud Resource Utilization Analysis",
    labels={
        "cpu_avg_percent": "Average CPU Usage (%)",
        "memory_avg_percent": "Average Memory Usage (%)"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Recommendations
st.header("💡 Cloud Cost Optimization Recommendations")

if not idle_resources.empty:

    st.write(
        f"CloudOpt identified {len(idle_resources)} "
        "potentially idle resources for review."
    )

    st.dataframe(
        idle_resources[
            [
                "resource_id",
                "environment",
                "region",
                "cpu_avg_percent",
                "memory_avg_percent",
                "last_used_days_ago",
                "estimated_monthly_cost_usd"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    for _, resource in idle_resources.iterrows():

        st.subheader(f"Resource: {resource['resource_id']}")

        st.write(f"Provider: {resource['provider']}")
        st.write(f"Environment: {resource['environment']}")
        st.write(f"Region: {resource['region']}")
        st.write(f"CPU Usage: {resource['cpu_avg_percent']}%")
        st.write(f"Memory Usage: {resource['memory_avg_percent']}%")
        st.write(
            f"Last Used: {resource['last_used_days_ago']} days ago"
        )

        cost = resource["estimated_monthly_cost_usd"]

        st.success(
            f"Potential Monthly Savings: ${cost:.2f}"
        )

        st.info(
            "Suggested Action: Review this resource for "
            "possible shutdown or downsizing."
        )

        st.divider()

else:
    st.success("No idle resource candidates found.")

# Download report
st.header("📥 Download Optimization Report")

report = idle_resources.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=report,
    file_name="CloudOpt_Optimization_Report.csv",
    mime="text/csv"
)

# Footer
st.divider()
st.caption("CloudOpt | Cloud Cost Optimization Dashboard")