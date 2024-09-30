# region imports
from AlgorithmImports import *
from NewsSentimentAlphaModel import NewsSentimentAlphaModel
from CalmarAlgorithm import CalmarAlgorithm
# endregion

class SPYDailyTraderAlgo(CalmarAlgorithm):

    def initialize(self):
        self.set_start_date(2019,1,1)
        self.set_end_date(2019, 12, 31)
        AUM = 1_000_000_000
        self.set_cash(AUM)
        self.starting_cash = AUM
        symbols = [Symbol.create(x, SecurityType.EQUITY, Market.USA) for x in ["SPY"]]
        self.set_universe_selection(ManualUniverseSelectionModel(symbols))
        self.set_alpha(NewsSentimentAlphaModel())
        self.set_portfolio_construction(EqualWeightingPortfolioConstructionModel()) 
        self.set_execution(ImmediateExecutionModel()) 
        self.set_risk_management(NullRiskManagementModel())
