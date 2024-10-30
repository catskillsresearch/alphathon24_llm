# region imports
from AlgorithmImports import *
# endregion

class QCPaperTradingBrokerageExampleAlgorithm(QCAlgorithm):

    def initialize(self):
        self.set_start_date(2021, 1, 1)
        self.set_cash(100000)

        self.set_brokerage_model(BrokerageName.QuantConnectBrokerage, AccountType.MARGIN)       
        self._symbol = self.add_equity("SPY", Resolution.SECOND, Market.USA, True, 1, True).symbol

        # Set default order properties
        self.default_order_properties.time_in_force = TimeInForce.DAY

    def on_data(self, data):
        if self.portfolio.invested:
            return
        
        # Place an order with the default order properties  
        self.market_order(self._symbol, 1)
        
        # Place an order with new order properties
        order_properties = OrderProperties()
        order_properties.time_in_force = TimeInForce.GOOD_TIL_CANCELED
        ticket = self.limit_order(self._symbol, 1, data[self._symbol].price * 1.1, order_properties = order_properties)
        
        # Update the order
        update_fields = UpdateOrderFields()
        update_fields.quantity = 2
        update_fields.limit_price = data[self._symbol].price * 1.05
        update_fields.tag = "Informative order tag"
        response = ticket.update(update_fields)
        if not self.live_mode and response.is_success:
            self.debug("Order updated successfully")
