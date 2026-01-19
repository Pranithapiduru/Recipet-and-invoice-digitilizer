import streamlit as st
import os


def render_sidebar():
    st.sidebar.markdown("## 📁 Receipt Vault")
    st.sidebar.caption("Digitize • Analyze • Track")

    st.sidebar.markdown("---")

    # ---------------- GEMINI API KEY INPUT ----------------
    st.sidebar.markdown("### 🔑 Gemini AI")
    gemini_key = st.sidebar.text_input(
        "Enter Gemini API Key",
        type="password",
        placeholder="AIza...",
        help="Required for AI-powered extraction, insights, and search"
    )

    if gemini_key:
        st.session_state["GEMINI_API_KEY"] = gemini_key
        os.environ["GEMINI_API_KEY"] = gemini_key
        st.sidebar.success("Gemini API key loaded")

    else:
        st.sidebar.info("AI features are disabled")

    st.sidebar.markdown("---")

    # ---------------- NAVIGATION ----------------
    menu = st.sidebar.radio(
        "Navigation",
        ["📤 Upload Receipt", "📊 Analytics Dashboard"]
    )

    return menu
