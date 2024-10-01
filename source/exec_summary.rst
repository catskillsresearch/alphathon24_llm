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

We ask GPT-4o to perform a forecasting prompt for each day, as in this example for 25SEP17:

.. code-block:: python

    You are an excellent financial time series forecaster.

    You are given the following information about an exchange-traded fund:

    * Today's date: 20170925
    * Today's closing price: 221.87
    * Tomorrow's Chronos-T5 mean forecast closing price: 221.87
    * Finbert assessment of percentage sentiment: negative 32.9%, neutral 26.2%, positive 40.9%
    * 20-day Exponential Moving Average price: 221.87
    * 5-day Momentum Percent: 1.36
    * 14-day Relative Strength Index: 81.79

    Please give me a bold and confident revised estimate of the mean closing price tomorrow,
    based on all of the above information.
    Please give me your 10 best estimates of tomorrow's price, separated by commas,
    with no additional commentary.

This output of this prompt is a vector which we take the mean of to give a tomorrow estimate.
For today's trading decision, if today's price is less than tomorrow estimate, we go long, otherwise we flatten to 0 position for the day.

For risk management we had a 1% stop loss.

Results on the testing period of 2018 were bad with no stop loss or a 2% stop loss but good with a 1% stop loss.  With a 1% stop loss we got an annual return of 4.72%.  
The S&P 500 annual return for 2018 was -6.24%.  So effectively we were up 11% over the benchmark.  There were 267 orders. Transaction costs were 0.489% of the final equity.  The Calmar Ratio was a stellar 47.37.  The Sharpe Ratio was a less stellar 0.137.  

The project is available on QuantConnect as https://www.quantconnect.com/project/19545822.


