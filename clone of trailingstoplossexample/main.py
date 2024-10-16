from datetime import datetime
from AlgorithmImports import *
class TrailingStopLoss(QCAlgorithm):
    def initialize(self):
        self.set_start_date(2024, 1, 1)
        self.set_end_date(2024, 10, 1)
        self.set_cash(100000)
        self.qqq = self.add_equity("QQQ", Resolution.HOUR).Symbol
        self.entry_ticket = None
        self.stop_market_ticket = None
        self.entry_time = datetime.min
        self.stop_market_order_fill_time = datetime.min
        self.highest_price = 0
        # Create a custom chart and add series with distinct colors
        chart = Chart("LarsWE")
        chart.add_series(Series("PF Value", SeriesType.LINE, "$", Color.BLUE))
        chart.add_series(Series("QQQ", SeriesType.LINE, "$", Color.RED))
        self.add_chart(chart)
    def on_data(self, data):
        price = self.securities[self.qqq].price
        # Use plot method to specify chart and series names
        self.plot("LarsWE", "PF Value", self.portfolio.total_portfolio_value)
        self.plot("LarsWE", "QQQ", price)
        if (self.time - self.stop_market_order_fill_time).days < 30:
            return
        if not self.portfolio.invested and not self.transactions.get_open_orders(self.qqq):
            quantity = self.calculate_order_quantity(self.qqq, 0.9)
            self.entry_ticket = self.limit_order(self.qqq, quantity, price, "Entry Order")
            self.entry_time = self.time
        if (self.time - self.entry_time).days > 1 and self.entry_ticket is not None and self.entry_ticket.status != OrderStatus.FILLED:
            self.entry_time = self.time
            update_fields = UpdateOrderFields()
            update_fields.limit_price = price
            self.entry_ticket.update(update_fields)
        if self.stop_market_ticket is not None and self.portfolio.invested:
            if price > self.highest_price:
                self.highest_price = price
                update_fields = UpdateOrderFields()
                update_fields.stop_price = price * 0.95
                self.stop_market_ticket.update(update_fields)
    def on_order_event(self, order_event):
        if order_event.status != OrderStatus.FILLED:
            return
        if self.entry_ticket is not None and self.entry_ticket.order_id == order_event.order_id:
            self.stop_market_ticket = self.stop_market_order(self.qqq, -self.entry_ticket.quantity, 0.95 * self.entry_ticket.average_fill_price)
        if self.stop_market_ticket is not None and self.stop_market_ticket.order_id == order_event.order_id: 
            self.stop_market_order_fill_time = self.time
            self.highest_price = 0
