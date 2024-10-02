Summary
=======

We assume a notional of $1B. Our daily trade happens at 9:31AM. We use LLMs and sentiment data to forecast 1 day forward prices based on prior day information.  We use this as an insight to outperform the S&P 500 by only timing buy and hold of SPY.  For risk management we had a 1% stop loss reset daily.  The strategy outperformed SPY by 11% in the in sample period with a 4.7% return and underperformed SPY by 8.4% in the out of sample period but returned 25% anyway.  It is a drawdown-averse SPY play.

We use the Tiingo news source for article fragments related to SPY. We use FinBert to assign a weight to negative, neutral and positive sentiment for the prior day to the trade. We use Chronos-T5 to forecast a mean 1D forward price for SPY. We use the default realistic margining Brokerage model in QuantConnect. We compute indicators 14-day RSI, 20-day EMA and 5-day Momentum Percentage up to the day prior to the trade. We hand the sentiment scores, today's price, Chronos-T5's 1 day forward price and the indicators to OpenAI gpt-4o model. We feed these to ChatGPT to get a revised forecast for SPY for tomorrow.

The final project is available on QuantConnect as https://www.quantconnect.com/project/19676468.
