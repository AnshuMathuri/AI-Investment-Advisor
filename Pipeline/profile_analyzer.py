from Pipeline.state import InvestmentState
from Pipeline.groq_client import GroqLLMClient


class ProfileAnalyzer:

    def __init__(self):

        self.llm = GroqLLMClient()

    def analyze(self, state: InvestmentState) -> InvestmentState:

        user_data = state["user_input"]

        prompt = f"""
You are an investment profile analyzer.

Analyze the following investor profile:

Age: {user_data["age"]}

Monthly Income: ₹{user_data["income"]}

Monthly Investment: ₹{user_data["monthly_investment"]}

Investment Horizon: {user_data["investment_horizon"]} years

Investment Goal: {user_data["investment_goal"]}

Risk Tolerance: {user_data["risk_tolerance"]}

Analyze the investor's financial profile.

Provide:
1. Investor profile
2. Financial capacity
3. Investment horizon assessment
4. Goal assessment
5. Important constraints
6. Key observations

Keep the response clear and concise.
"""

        profile_summary = self.llm.generate(prompt)

        state["profile_summary"] = profile_summary

        return state