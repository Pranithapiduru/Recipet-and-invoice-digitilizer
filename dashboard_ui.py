import streamlit as st
import pandas as pd

from database.queries import fetch_receipts
from analytics.pie_chart import merchant_spending_pie
from analytics.bar_chart import merchant_spending_bar
from analytics.timeline_chart import spending_timeline
from analytics.search import search_receipts

# ✅ AI INSIGHTS
from ai.insights import generate_ai_insights


def render_dashboard_ui():

    st.header("📊 Analytics Dashboard")
    st.caption("Visual and AI-powered insights from your stored receipts")

    df = fetch_receipts()

    if df.empty:
        st.warning("No receipts available yet.")
        return

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # ---------------- SEARCH ----------------
    search_query = st.text_input("🔍 Search receipts")
    filtered = search_receipts(df, search_query)

    # ---------------- TABLE ----------------
    st.subheader("📋 Receipt Records")
    st.dataframe(filtered, use_container_width=True)

    # ---------------- CHARTS ----------------
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            merchant_spending_pie(filtered),
            use_container_width=True
        )
    with col2:
        st.plotly_chart(
            merchant_spending_bar(filtered),
            use_container_width=True
        )

    st.plotly_chart(
        spending_timeline(filtered),
        use_container_width=True
    )

    # ---------------- AI INSIGHTS ----------------
    st.subheader("🤖 AI Spending Insights")

    try:
        insights = generate_ai_insights(filtered)
        st.success(insights)
    except Exception:
        st.info("Enter Gemini API key in sidebar to enable AI insights.")
