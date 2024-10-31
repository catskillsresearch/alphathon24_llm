from datetime import datetime, timedelta
from AlgorithmImports import QCAlgorithm, Resolution, Slice

class CalmarRatioOptimizer(QCAlgorithm):
    def initialize(self):
        self.set_start_date(2023, 4, 29)
        self.set_cash(2100)
        self.symbols = [self.add_equity(symbol, Resolution.DAILY).symbol for symbol in ["DFIV", "SOXX", "JPST", "XLK", "SMH", "VBR"]]
        self.rebalance_time = datetime.min

        # Set initial holdings
        initial_holdings = {"DFIV": 1, "SOXX": 1, "JPST": 22, "XLK": 1, "SMH": 1, "VBR": 1}
        for symbol, quantity in initial_holdings.items():
            self.market_order(symbol, quantity)

    def on_data(self, data: Slice):
        if self.time - self.rebalance_time < timedelta(days=1):
            return

        self.rebalance_time = self.time
        history = self.history(self.symbols, 30, Resolution.DAILY)
        calmar_ratios = {}
        momentums = {}

        for symbol in self.symbols:
            prices = history.loc[symbol].close
            returns = prices.pct_change().dropna()
            max_drawdown = (prices.cummax() - prices).max()
            calmar_ratio = returns.mean() / max_drawdown if max_drawdown != 0 else 0
            calmar_ratios[symbol] = calmar_ratio

            # Calculate 5-day momentum
            if len(prices) >= 5:
                recent_prices = prices[-5:]
                momentum = (recent_prices[-1] - recent_prices[0]) / recent_prices[0]
                momentums[symbol] = momentum
            else:
                momentums[symbol] = 0

        # Normalize and combine Calmar ratio and momentum
        total_calmar = sum(calmar_ratios.values())
        total_momentum = sum(momentums.values())
        weights = {symbol: (calmar_ratios[symbol] / total_calmar + momentums[symbol] / total_momentum) / 2 for symbol in self.symbols}

        for symbol, weight in weights.items():
            self.set_holdings(symbol, weight)
