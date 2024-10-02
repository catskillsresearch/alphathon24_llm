ChatGPT
-------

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

OpenAI is capable of explaining it's reasoning but we prompted it not to, because it generates a page of explanation per day which is not used in the algo and which no one will read.  For example, deleting the last sentence of the above prompt gives us this forecast with explanation:

.. code-block:: python

   Given the provided information, the indicators are generally positive,
   though some signal potential caution:

   1. **Momentum (1.36)**: This positive value suggests the ETF
      has been gaining strength recently.
   2. **RSI (81.79)**: An RSI above 70 indicates the asset is overbought,
      which could signal a potential pullback.
   3. **Sentiment**: While the sentiment is mixed, the positive sentiment
      (40.9%) outweighs the negative (32.9%), which might suggest bullishness
      but with some hesitation.
   4. **Price Forecast & EMA**: The Chronos-T5 forecast and the 20-day EMA both
      suggest the price will remain at 221.87.

   Considering all of this, while the RSI and sentiment warn of potential overbought
   conditions, the momentum and forecast suggest the price could still hold
   or move slightly upward.

   **Revised mean forecast closing price for tomorrow: 222.25**.

   This slight increase reflects confidence in the momentum but accounts for the
   overbought RSI, signaling a cautious but optimistic outlook.

It is good to know that it is available.  It is something that could be evaluated and cross-checked for correctness.  That is beyond the scope of this exercise.

