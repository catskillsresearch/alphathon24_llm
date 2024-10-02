# region imports
from AlgorithmImports import *
from collections import defaultdict
from io import StringIO
# endregion

class SPYDailyTraderAlgo(QCAlgorithm):

    def initialize(self):
        self.debug('Hail Mary')
        if False:
            self.set_start_date(2018, 1,1)
            self.set_end_date(2018,12,31)
        else:
            self.set_start_date(2019,1,1)
            self.set_end_date(2019, 2, 28)
        AUM = 1_000_000_000
        self.set_cash(AUM)
        self.starting_cash = AUM
        self.strategy = 'Tingo+Finbert+ChronosT5+OpenAI'
        self.set_strategy_name()
        self.load_openai_forecast()  
        self.opening_prices = {}
        self.equity_over_time = defaultdict(float)
        self.spy = self.add_equity("SPY", Resolution.DAILY).symbol
        self.schedule.on(self.date_rules.every_day("SPY"), 
                         self.time_rules.after_market_open("SPY", 1), 
                         self._rebalance)

    def _rebalance(self):
        fwd = self.get_forecast()
        today = self.securities[self.spy].price
        weight = 1 if fwd > today else 0
        self.set_holdings(self.spy, weight, True)

    def on_securities_changed(self, changes):
        for security in changes.added_securities:
            self.set_holdings(security.Symbol, 1 / len(changes.added_securities))
        for security in changes.removed_securities:
            self.liquidate(security.Symbol)

    def set_strategy_name(self):
        ss = str(self.strategy)
        sd = str(self.start_date)[0:10].replace('-','')
        se = str(self.end_date)[0:10].replace('-','')
        self.set_name(f"{ss} {sd}-{se}")

    def get_forecast(self, current_date):
        current_date = self.Time.date()
        dt = int(str(current_date)[0:10].replace('-',''))
        return self.forecast[dt]
    
    def load_openai_forecast(self):
        fn = 'forecast_ericson.json'
        ss = self.object_store.read(fn)
        ss1 = ss.split('\n')
        ss2 = ss1[1:]
        ss3 = [x.split(',') for x in ss2 if x]
        self.forecast = {int(x): float(y) for x,y in ss3}

    def on_end_of_algorithm(self):
        # Cancel all open orders before liquidation
        self.transactions.cancel_open_orders()
        self.debug("All open orders cancelled.")

        # Liquidate all positions
        self.liquidate()
        self.debug("All positions have been liquidated.")

        # Calculate the Calmar Ratio
        annualized_return = self.calculate_annualized_return()
        max_drawdown = self.calculate_max_drawdown()
        calmar_ratio = annualized_return / abs(max_drawdown)
        self.set_runtime_statistic("Calmar Ratio", round(calmar_ratio, 2))
        self.debug(f'Calmar Ratio: {calmar_ratio}')

    def calculate_annualized_return(self) -> float:
        starting_capital = self.starting_cash
        final_capital = self.portfolio.total_portfolio_value
        years = (self.end_date - self.start_date).days / 365.25
        return ((final_capital / starting_capital) ** (1 / years)) - 1

    def calculate_max_drawdown(self) -> float:
        peak = -float('inf')
        max_drawdown = 0.001
        for time, value in self.equity_over_time.items():
            if value > peak:
                peak = value
            drawdown = (peak - value) / peak
            if drawdown > max_drawdown:
                max_drawdown = drawdown
        return max_drawdown
