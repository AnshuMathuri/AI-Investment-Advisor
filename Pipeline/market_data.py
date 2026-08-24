import yfinance as yf

from Pipeline.state import InvestmentState


class MarketDataService:

    def get_price(self, ticker: str):

        if not isinstance(ticker, str):
            return None

        ticker = ticker.strip().upper()

        if not ticker:
            return None

        stock = yf.Ticker(ticker)

        history = stock.history(period="5d")

        if history.empty:
            return None

        latest_price = history["Close"].iloc[-1]

        return round(float(latest_price), 2)

    def get_prices(self, state: InvestmentState) -> InvestmentState:

        suggestions = state["investment_suggestions"]

        market_data = {}

        for item in suggestions:

            ticker = item["ticker"]

            price = self.get_price(ticker)

            market_data[ticker] = {
                "name": item["name"],
                "category": item["category"],
                "current_price": price
            }

        state["market_data"] = market_data

        return state