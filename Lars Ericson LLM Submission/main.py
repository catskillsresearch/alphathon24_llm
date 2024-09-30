# region imports
from AlgorithmImports import *
from NewsSentimentAlphaModel import NewsSentimentAlphaModel
from CalmarAlgorithm import CalmarAlgorithm
# endregion

class SPYDailyTraderAlgo(CalmarAlgorithm):

    def initialize(self):
        if True:
            self.set_start_date(2018, 1,1)
            self.set_end_date(2018,12,31)
        else:
            self.set_start_date(2019,1,1)
            self.set_end_date(2019, 2, 31)   
        AUM = 1_000_000_000
        if 0:
            cutoff = 5.82
            span = 100
        else:
            cutoff = 1.5
            span=10
        self.set_cash(AUM)
        self.starting_cash = AUM
        symbols = [Symbol.create(x, SecurityType.EQUITY, Market.USA) for x in ["SPY"]]
        self.set_universe_selection(ManualUniverseSelectionModel(symbols))
        self.set_alpha(NewsSentimentAlphaModel(self, cutoff, span))
        self.set_portfolio_construction(EqualWeightingPortfolioConstructionModel()) 
        self.set_execution(ImmediateExecutionModel()) 
        self.set_risk_management(NullRiskManagementModel())
        self.strategy = 'Tiingo news sentiment'
        self.set_strategy_name()

    def set_strategy_name(self):
        ss = str(self.strategy)
        sd = str(self.start_date)[0:10].replace('-','')
        se = str(self.end_date)[0:10].replace('-','')
        self.set_name(f"{ss} {sd}-{se}")
