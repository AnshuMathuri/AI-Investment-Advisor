from typing import TypedDict


class InvestmentState(TypedDict):

    user_input: dict

    profile_summary: str

    risk_profile: str

    allocation: dict

    investment_suggestions: list

    market_data: dict

    retrieved_content: list

    final_summary: str