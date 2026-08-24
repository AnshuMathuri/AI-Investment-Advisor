from Pipeline.state import InvestmentState


class UserInput:

    def collect(
        self,
        user_data: dict,
        state: InvestmentState
    ) -> InvestmentState:

        state["user_input"] = user_data

        return state
    