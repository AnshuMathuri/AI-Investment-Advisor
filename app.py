import streamlit as st
from pathlib import Path

from Investment_graph import InvestmentGraph


st.set_page_config(
    page_title="AI Investment Advisor",
    page_icon="📈",
    layout="wide"
)


# --------------------------------------------------
# Load CSS
# --------------------------------------------------

css_path = Path("style.css")

if css_path.exists():

    with open(css_path, "r", encoding="utf-8") as file:

        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


# --------------------------------------------------
# Header
# --------------------------------------------------

st.markdown(
    '<div class="title">📈 AI Investment Advisor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-powered personalized investment analysis</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# User Input
# --------------------------------------------------

st.subheader("👤 Investor Profile")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=25
    )

    income = st.number_input(
        "Monthly Income (₹)",
        min_value=0.0,
        value=50000.0
    )

    monthly_investment = st.number_input(
        "Monthly Investment (₹)",
        min_value=0.0,
        value=10000.0
    )


with col2:

    investment_horizon = st.number_input(
        "Investment Horizon (Years)",
        min_value=1,
        max_value=50,
        value=10
    )

    investment_goal = st.text_input(
        "Investment Goal",
        placeholder="e.g. Wealth Creation"
    )

    risk_tolerance = st.selectbox(
        "Risk Tolerance",
        [
            "low",
            "medium",
            "high"
        ]
    )


st.header("📄 Investment Documents")

uploaded_files = st.file_uploader(
        "Upload one or more investment PDFs",
        type=["pdf"],
        accept_multiple_files=True)

if uploaded_files:

        st.success(
            f"{len(uploaded_files)} PDF(s) selected."
        )

        for uploaded_file in uploaded_files:

            st.write(
                f"📄 {uploaded_file.name}"
            )


# --------------------------------------------------
# Analyze Button
# --------------------------------------------------

if st.button(
    "🚀 Analyze Investment",
    use_container_width=True
):

    user_data = {

        "age": age,

        "income": income,

        "monthly_investment": monthly_investment,

        "investment_horizon": investment_horizon,

        "investment_goal": investment_goal,

        "risk_tolerance": risk_tolerance
    }

    initial_state = {
        "user_input": user_data
    }

    try:

        with st.spinner(
            "Analyzing your investment profile..."
        ):

            investment_graph = InvestmentGraph()

            app = investment_graph.build()

            result = app.invoke(
                initial_state
            )

        st.success(
            "Investment analysis completed!"
        )

        # ------------------------------------------
        # Results
        # ------------------------------------------

        st.subheader("📊 Investment Analysis")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Risk Profile",
                "Analyzed"
            )

        with col2:

            st.metric(
                "Investment Horizon",
                f"{investment_horizon} Years"
            )

        with col3:

            st.metric(
                "Monthly Investment",
                f"₹{monthly_investment:,.0f}"
            )

        # ------------------------------------------
        # Risk Analysis
        # ------------------------------------------

        st.subheader("⚠️ Risk Analysis")

        st.write(
            result.get(
                "risk_profile",
                "Risk analysis unavailable."
            )
        )

        # ------------------------------------------
        # Asset Allocation
        # ------------------------------------------

        st.subheader("💰 Asset Allocation")

        st.write(
            result.get(
                "allocation",
                "Allocation unavailable."
            )
        )

        # ------------------------------------------
        # Investment Suggestions
        # ------------------------------------------

        st.subheader("📈 Investment Suggestions")

        st.write(
            result.get(
                "investment_suggestions",
                "Suggestions unavailable."
            )
        )

        # ------------------------------------------
        # Market Data
        # ------------------------------------------

        st.subheader("💹 Market Data")

        market_data = result.get(
            "market_data",
            {}
        )

        if market_data:

            st.json(market_data)

        else:

            st.info(
                "Market data unavailable."
            )

        # ------------------------------------------
        # Final Report
        # ------------------------------------------

        st.subheader("📋 Final Investment Report")

        st.markdown(
            f"""
            <div class="result">
            {result.get("final_summary", "Report unavailable.")}
            </div>
            """,
            unsafe_allow_html=True
        )

    except Exception as e:

        st.error(
            f"Something went wrong: {e}"
        )