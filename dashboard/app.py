import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

def load_metrics():
    metrics_file = '/data/metrics.json'
    if os.path.exists(metrics_file):
        with open(metrics_file) as f:
            return json.load(f)
    else:
        return []

metrics = load_metrics()

st.title("AI Assessment Dashboard")

if not metrics:
    st.write("No metrics data available. Run the tasks to collect data.")
else:
    # Latency over time
    latency_data = [m for m in metrics if 'latency_ms' in m]
    if latency_data:
        df_latency = pd.DataFrame(latency_data)
        df_latency['timestamp'] = pd.to_datetime(df_latency['timestamp'], unit='s')
        fig_latency = px.line(df_latency, x='timestamp', y='latency_ms', title='Latency Over Time')
        st.plotly_chart(fig_latency)

    # Cost over time
    cost_data = [m for m in metrics if 'cost_usd' in m]
    if cost_data:
        df_cost = pd.DataFrame(cost_data)
        df_cost['timestamp'] = pd.to_datetime(df_cost['timestamp'], unit='s')
        fig_cost = px.line(df_cost, x='timestamp', y='cost_usd', title='Cost Over Time')
        st.plotly_chart(fig_cost)

    # Retrieval accuracy curves
    accuracy_data = [m for m in metrics if 'top5_accuracy' in m]
    if accuracy_data:
        df_accuracy = pd.DataFrame(accuracy_data)
        df_accuracy['timestamp'] = pd.to_datetime(df_accuracy['timestamp'], unit='s')
        fig_accuracy = px.line(df_accuracy, x='timestamp', y='top5_accuracy', title='Retrieval Accuracy Over Time')
        st.plotly_chart(fig_accuracy)

    # Agent success/failure
    agent_data = [m for m in metrics if 'status' in m]
    if agent_data:
        success_count = sum(1 for m in agent_data if m['status'] == 'success')
        failure_count = len(agent_data) - success_count
        df_agent = pd.DataFrame({
            'Status': ['Success', 'Failure'],
            'Count': [success_count, failure_count]
        })
        fig_agent = px.bar(df_agent, x='Status', y='Count', title='Agent Success/Failure Breakdown')
        st.plotly_chart(fig_agent)