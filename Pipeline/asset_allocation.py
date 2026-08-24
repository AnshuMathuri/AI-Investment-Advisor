from Pipeline.state import InvestmentState
from Pipeline.groq_client import GroqLLMClient


class AssetAllocator:

    def __init__(self):

        self.llm = GroqLLMClient()

    def allocate(self, state: InvestmentState) -> InvestmentState:

        risk_profile = state["risk_profile"]

        prompt = f"""
You are a portfolio allocation assistant.

The investor has the following risk assessment:

{risk_profile}

Create a simple asset allocation for:

1. Equity / Stocks
2. Bonds / Fixed Income
3. Cash / Liquid Assets

Rules:

- Total allocation must equal 100%.
- Allocation should match the investor's risk level.
- Give a short reason for each allocation.

Return the result in this format:

Equity: XX%
Bonds: XX%
Cash: XX%

Reason:
...
"""

        allocation = self.llm.generate(prompt)

        state["allocation"] = allocation

        return state