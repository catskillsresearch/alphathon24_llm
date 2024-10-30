o# region imports
from AlgorithmImports import *
import math
# endregion

def debttoequity(foo):
    bar = foo.FinancialStatements.BalanceSheet
    dot = bar.TotalDebt.value
    glitch = bar.TotalEquity.value
    if glitch <= 0:
        return 100
    hasgod = dot/glitch
    return hasgod

class IsaacMagic(QCAlgorithm):

    def Initialize(self):
        self.SetStartDate(1998,1,3)
        self.SetEndDate(2008, 1, 3)
        self.SetCash(100000)
        self.rebalanceTime = datetime.min
        self.activeStocks = set()
        self.AddUniverse(self.CoarseFilter, self.FineFilter)
        self.UniverseSettings.Resolution = Resolution.Hour
        self.portfolioTargets = []
        self.rebalance_years = 0.5
        self.rebalance_days = int(365*self.rebalance_years)
        self.mkt_cap_min = 75_000_000
        self.mkt_cap_max = 100_000_000_000

    def CoarseFilter(self, coarse):
        # Rebalancing monthly
        if self.Time <= self.rebalanceTime:
            return self.Universe.Unchanged
        self.rebalanceTime = self.Time + timedelta(self.rebalance_days)
        s0 = sorted(coarse, key=lambda x: x.DollarVolume, reverse=True)
        s1 = [x for x in s0 \
                if x.HasFundamentalData and x.DollarVolume > 0 and x.MarketCap >= self.mkt_cap_min and x.MarketCap <= self.mkt_cap_max]
        s2 = [x for x in s1 if \
            math.isfinite(x.FinancialStatements.IncomeStatement.OperatingIncome.TwelveMonths) and \
            x.FinancialStatements.IncomeStatement.OperatingIncome.TwelveMonths > 0]
        s3 = sorted(s2, key=lambda x: x.MarketCap)
        s5 = [x for x in s3 if debttoequity(x) < 0.2]
        s6 = [x.Symbol for x in s5 \u
                   if math.isfinite(x.valuation_ratios.DivYield5Year) and \
                  x.valuation_ratios.DivYield5Year > 0]
        bar = ' '.join([x.value for x in s6][0:20])
        return s6[0:20]

    def FineFilter(self, fine):
        chosen = [x.Symbol for x in fine]
        return chosen

    def OnSecuritiesChanged(self, changes):
        # close positions in removed securities
        for x in changes.RemovedSecurities:
            self.Liquidate(x.Symbol)
            if x.Symbol in self.activeStocks:
                self.activeStocks.remove(x.Symbol)
        
        # can't open positions here since data might not be added correctly yet
        for x in changes.AddedSecurities:
            self.activeStocks.add(x.Symbol)   

        # adjust targets if universe has changed
        self.portfolioTargets = [PortfolioTarget(symbol, 1/len(self.activeStocks)) 
                            for symbol in self.activeStocks]

    def OnData(self, data):

        if self.portfolioTargets == []:
            return
        
        for symbol in self.activeStocks:
            if symbol not in data:
                return
        
        self.SetHoldings(self.portfolioTargets)
        
        self.portfolioTargets = []

