from langgraph.graph import StateGraph

from Pipeline.state import InvestmentState
from Pipeline.profile_analyzer import ProfileAnalyzer
from Pipeline.risk_analyzer import RiskAnalyzer
from Pipeline.asset_allocation import AssetAllocator
from Pipeline.investment_suggestion import InvestmentSuggester
from Pipeline.market_data import MarketDataService
from Pipeline.final_summary import FinalSummary


class InvestmentGraph:

    def __init__(self):

        self.profile_analyzer = ProfileAnalyzer()

        self.risk_analyzer = RiskAnalyzer()

        self.asset_allocator = AssetAllocator()

        self.investment_suggester = InvestmentSuggester()

        self.market_data = MarketDataService()

        self.final_summary = FinalSummary()

    def build(self):

        graph = StateGraph(InvestmentState)

        graph.add_node(
            "analyzer",
            self.profile_analyzer.analyze
        )

        graph.add_node(
            "risk",
            self.risk_analyzer.analyze
        )

        graph.add_node(
            "allocate",
            self.asset_allocator.allocate
        )

        graph.add_node(
            "suggest",
            self.investment_suggester.suggest
        )

        graph.add_node(
            "prices",
            self.market_data.get_prices
        )

        graph.add_node(
            "summary",
            self.final_summary.generate
        )

        # Start directly from analyzer
        # because Streamlit already collects user input

        graph.set_entry_point("analyzer")

        graph.add_edge(
            "analyzer",
            "risk"
        )

        graph.add_edge(
            "risk",
            "allocate"
        )

        graph.add_edge(
            "allocate",
            "suggest"
        )

        graph.add_edge(
            "suggest",
            "prices"
        )

        graph.add_edge(
            "prices",
            "summary"
        )

        graph.set_finish_point("summary")

        return graph.compile()