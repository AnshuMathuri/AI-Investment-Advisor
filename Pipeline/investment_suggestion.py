import json

from Pipeline.state import InvestmentState
from Pipeline.groq_client import GroqLLMClient


class InvestmentSuggester:

    def __init__(self):

        self.llm = GroqLLMClient()

    def suggest(self, state: InvestmentState) -> InvestmentState:

        user_data = state["user_input"]

        risk_profile = state["risk_profile"]

        allocation = state["allocation"]

        prompt = f"""
You are an investment research assistant.

Investor information:

Age: {user_data["age"]}

Investment Goal:
{user_data["investment_goal"]}

Investment Horizon:
{user_data["investment_horizon"]} years

Risk Profile:
{risk_profile}

Suggested Allocation:
{allocation}

Suggest exactly 3 suitable ETFs.

Return ONLY valid JSON.

Use this exact format:

[
    {{
        "ticker": "VOO",
        "name": "Vanguard S&P 500 ETF",
        "category": "Equity ETF"
    }},
    {{
        "ticker": "BND",
        "name": "Vanguard Total Bond Market ETF",
        "category": "Bond ETF"
    }}
]

Important:
- ticker must be a valid Yahoo Finance ticker
- do not add explanations
- do not use markdown
- return only JSON
"""

        response = self.llm.generate(prompt)

        suggestions = json.loads(response)

        state["investment_suggestions"] = suggestions

        return state