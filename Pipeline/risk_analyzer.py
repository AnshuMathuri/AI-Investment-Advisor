from Pipeline.state import InvestmentState
from Pipeline.groq_client import GroqLLMClient


class RiskAnalyzer:

    def __init__(self):

        self.llm = GroqLLMClient()

    def analyze(self, state: InvestmentState) -> InvestmentState:

        user_data = state["user_input"]

        prompt = f"""
You are an investment risk analyst.

Analyze the investor's risk profile.

Investor Information:

Age: {user_data["age"]}

Monthly Income: ₹{user_data["income"]}

Monthly Investment: ₹{user_data["monthly_investment"]}

Investment Horizon: {user_data["investment_horizon"]} years

Investment Goal: {user_data["investment_goal"]}

Stated Risk Tolerance: {user_data["risk_tolerance"]}

Classify the investor into:

- Low Risk
- Moderate Risk
- High Risk

Consider:

1. Age
2. Investment horizon
3. Income
4. Monthly investment capacity
5. Investment goal
6. Stated risk tolerance

Explain the reasoning briefly.

Return a concise risk assessment.
"""

        risk_profile = self.llm.generate(prompt)

        state["risk_profile"] = risk_profile

        return state