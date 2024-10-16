Executive Summary
=================

We use LLMs and sentiment data to forecast 1 day forward prices and we use this as an insight to outperform the S&P 500 by only timing buy and hold of SPY.
We assume a notional of $1B. Our daily trade happens at 9:31AM.
We use the Tiingo news source for article fragments related to SPY.
We use FinBert to assign a weight to negative, neutral and positive sentiment for the prior day to the trade.
We use Chronos-T5 to forecast a mean 1D forward price for SPY.
We use the default realistic margining Brokerage model in QC.
We compute indicators 14-day RSI, 20-day EMA and 5-day Momentum Percentage up to the day prior to the trade.
We hand the sentiment scores, today's price, Chronos-T5's 1 day forward price and the indicators to OpenAI gpt-4o model.
We feed these to ChatGPT to get a revised forecast for SPY for tomorrow.
For risk management we had a 1% stop loss.
For the in-sample testing period of 2018 with a 1% stop loss we got an annual return of 4.72%.  
The S&P 500 annual return for 2018 was -6.24%.  So effectively we were up 11% over the benchmark.  There were 267 orders. Transaction costs were 0.489% of the final equity.  The Calmar Ratio was 47.37.  The Sharpe Ratio was 0.137.
The out-of-sample testing period was xx to xx.  Results were xxx.
The final project is available on QuantConnect as https://www.quantconnect.com/project/19676468.

