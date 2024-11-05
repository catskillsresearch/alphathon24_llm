# region imports
from AlgorithmImports import *
import torch
from chronos import ChronosPipeline
from scipy.optimize import minimize
from transformers import set_seed 
# endregion

class HuggingFaceBaseModelDemo(QCAlgorithm):
    def initialize(self):
        os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'
        torch.use_deterministic_algorithms(False)
        self.set_start_date(2019, 1, 1)
        self.set_end_date(2020, 4, 1)
        self.set_cash(100_000)
        self.settings.min_absolute_portfolio_target_percentage = 0
        set_seed(1)
        self._pipeline = ChronosPipeline.from_pretrained(
            "amazon/chronos-t5-tiny",
            device_map="cuda" if torch.cuda.is_available() else "cpu",
            torch_dtype=torch.bfloat16,
        )
        self.etfs = ['SPY', 'IVV', 'VOO', 'VTI', 'QQQ']
        self.symbols = [self.add_equity(etf, Resolution.MINUTE).symbol for etf in self.etfs]
        self.spy = self.symbols[0]
        self.set_benchmark("SPY")
        self._lookback_period = timedelta(
            365 * self.get_parameter('lookback_years', 1)
        )
        self._prediction_length = 3 * 21
        self._last_rebalance = datetime.min
        self.schedule.on(
            self.date_rules.month_start(self.spy, 1), 
            self.time_rules.midnight, 
            self._trade
        )
        self.set_warmup(timedelta(31))
    def on_warmup_finished(self):
        self._trade()
    def _sharpe_ratio(self, weights, returns, risk_free_rate, trading_days_per_year=252):
        mean_returns = returns.mean() * trading_days_per_year 
        cov_matrix = returns.cov() * trading_days_per_year
        portfolio_return = np.sum(mean_returns * weights)
        portfolio_std = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
        sharpe_ratio = (portfolio_return - risk_free_rate) / portfolio_std
        return -sharpe_ratio
    def _optimize_portfolio(self, equity_curves):
        returns = equity_curves.pct_change().dropna()
        num_assets = returns.shape[1]
        initial_guess = num_assets * [1. / num_assets,]
        result = minimize(
            self._sharpe_ratio, 
            initial_guess, 
            args=(
                returns,
                self.risk_free_interest_rate_model.get_interest_rate(self.time)
            ), 
            method='SLSQP', 
            bounds=tuple((0, 1) for _ in range(num_assets)), 
            constraints=(
                {'type': 'eq', 'fun': lambda weights: np.sum(weights) - 1}
            )
        )    
        return result.x
    def _trade(self):
        if self.is_warming_up:
            return
        if self.time - self._last_rebalance < timedelta(80):
            return  
        self._last_rebalance = self.time
        history = self.history(self.symbols, self._lookback_period, Resolution.DAILY)['close'].unstack(0)
        all_forecasts = self._pipeline.predict(
            [
                torch.tensor(history[symbol].dropna()) 
                for symbol in self.symbols
            ], 
            self._prediction_length
        )
        forecasts_df = pd.DataFrame(
            {
                symbol: np.quantile(
                    all_forecasts[i].numpy(), 0.5, axis=0
                )
                for i, symbol in enumerate(self.symbols)
            }
        )
        optimal_weights = self._optimize_portfolio(forecasts_df)
        self.set_holdings([
            PortfolioTarget(symbol, optimal_weights[i])
            for i, symbol in enumerate(self.symbols)
        ])
