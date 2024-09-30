# region imports
from AlgorithmImports import *
from CalmarAlgorithm import CalmarAlgorithm
from io import StringIO
# endregion

class SPYDailyTraderAlgo(CalmarAlgorithm):

    def initialize(self):
        if False:
            self.set_start_date(2018, 1,1)
            self.set_end_date(2018,12,31)
        else:
            self.set_start_date(2019,1,1)
            self.set_end_date(2019, 2, 31)   
        AUM = 1_000_000_000
        self.set_cash(AUM)
        self.starting_cash = AUM
        self.spy = Symbol.create('SPY', SecurityType.EQUITY, Market.USA)
        self.schedule.on(
            self.date_rules.every_day(self.spy),
            self.time_rules.before_market_open(self.spy, 10), self._rebalance)
        self.set_universe_selection(ManualUniverseSelectionModel([self.spy]))
        self.strategy = 'Tingo+Finbert+ChronosT5+OpenAI'
        self.set_strategy_name()
        self.load_openai_forecast()      

    def set_strategy_name(self):
        ss = str(self.strategy)
        sd = str(self.start_date)[0:10].replace('-','')
        se = str(self.end_date)[0:10].replace('-','')
        self.set_name(f"{ss} {sd}-{se}")

    def _rebalance(self):
        if not self._universe.selected:
            return
        n = len(self._universe.selected)
        symbols = [symbol for symbol in self._universe.selected if self.securities[symbol].price]
        if not symbols:
            return
        fwd = self.get_forecast()xshell
        today = data.bars[self.spy].close
        weight = 1 if fwd > today else 0
        self.set_holdings(self.spy, weight, True)

    def get_forecast(self, current_date):
        current_date = self.Time.date()
        dt = int(str(current_date)[0:10].replace('-',''))
        return self.forecast[dt]
    
    def load_openai_forecast(self):
        ss = self.object_store.read(fn)
        df = pd.read_csv(StringIO(ss))
        self.forecast = dict([(int(x), y) for x,y in df.values])

    def __init__(self):
        super().__init__()
