#region imports
from AlgorithmImports import *

from alpha import IntradayMomentumAlphaModel
from execution import CloseOnCloseExecutionModel
#endregion


class IntradayETFMomentumAlgorithm(QCAlgorithm):

    def initialize(self):
        self.set_start_date(2024, 8, 20)
        self.set_end_date(2024, 9, 1)
        self.set_cash(25000)
        
        tickers = ['SPY',  # S&P 500
                    'QQQ',
                   'IWM',  # Russell 2000
                   'IYR'   # Real Estate ETF
        ]
        symbols = [self.add_equity(ticker, Resolution.MINUTE, Market.USA, True, 1, True).symbol for ticker in tickers ]
        self.set_universe_selection(ManualUniverseSelectionModel(symbols))
        self.universe_settings.resolution = Resolution.MINUTE
        
        self.set_alpha(IntradayMomentumAlphaModel(self))
        self.set_portfolio_construction(EqualWeightingPortfolioConstructionModel(lambda _: None))
        self.set_execution(CloseOnCloseExecutionModel())
        
        self.set_brokerage_model(BrokerageName.QuantConnectBrokerage, AccountType.MARGIN)       

        # Set default order properties
        self.default_order_properties.time_in_force = TimeInForce.DAY
