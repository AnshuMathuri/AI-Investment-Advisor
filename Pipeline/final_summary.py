from Pipeline.state import InvestmentState
from Pipeline.groq_client import GroqLLMClient


class FinalSummary:

    def __init__(self):

        self.llm = GroqLLMClient()

    def generate(self, state: InvestmentState) -> InvestmentState:

        user_data = state["user_input"]

        risk_profile = state["risk_profile"]

        allocation = state["allocation"]

        suggestions = state["investment_suggestions"]

        market_data = state.get(
            "market_data",
            {}
        )

        retrieved_context = state.get(
            "retrieved_context",
            []
        )

        context_text = "\n\n".join(
            document.page_content
            for document in retrieved_context
        )

        prompt = f"""
You are an AI investment research assistant.

Create a final investment analysis report.

USER INFORMATION
----------------
Age: {user_data["age"]}
Monthly Income: ₹{user_data["income"]}
Monthly Investment: ₹{user_data["monthly_investment"]}
Investment Horizon: {user_data["investment_horizon"]} years
Investment Goal: {user_data["investment_goal"]}
Risk Tolerance: {user_data["risk_tolerance"]}

RISK ANALYSIS
-------------
{risk_profile}

ASSET ALLOCATION
----------------
{allocation}

INVESTMENT SUGGESTIONS
----------------------
{suggestions}

MARKET DATA
-----------
{market_data}

FINANCIAL DOCUMENT CONTEXT
--------------------------
{context_text}

Create the report with these sections:

1. Investor Profile
2. Risk Assessment
3. Suggested Asset Allocation
4. Investment / ETF Ideas
5. Current Market Information
6. Relevant Financial Information
7. Key Risks
8. Important Considerations

Do not guarantee returns.

Clearly state that this is educational
investment information and not a substitute
for professional financial advice.
"""

        final_report = self.llm.generate(
            prompt
        )

        state["final_summary"] = final_report

        return state