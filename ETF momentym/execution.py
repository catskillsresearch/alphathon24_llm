#region imports
from AlgorithmImports import *
#endregion


class CloseOnCloseExecutionModel(ExecutionModel):
    """
    Provides an implementation of IExecutionModel that immediately submits a market order to achieve 
    the desired portfolio targets and an associated market on close order.
    """

    def __init__(self):
        self._targets_collection = PortfolioTargetCollection()
        self._invested_symbols = []

    def execute(self, algorithm, targets):
        """
        Immediately submits orders for the specified portfolio targets.
        Input:
         - algorithm
            Algorithm instance running the backtest
         - targets
            The portfolio targets to be ordered
        """
        # for performance we check count value, OrderByMarginImpact and ClearFulfilled are expensive to call
        self._targets_collection.add_range(targets)
        if self._targets_collection.count > 0:
            for target in self._targets_collection.order_by_margin_impact(algorithm):
                # calculate remaining quantity to be ordered
                quantity = OrderSizing.get_unordered_quantity(algorithm, target)
                if quantity == 0:
                    continue
                
                algorithm.market_order(target.symbol, quantity)
                algorithm.market_on_close_order(target.symbol, -quantity)
                
            self._targets_collection.clear_fulfilled(algorithm)
        
