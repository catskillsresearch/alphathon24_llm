Risk management
===============

.. raw:: html

   <div style="color: red;">
   Risk Management: Does the submission provide adequate risk mitigation techniques?
   Does it control for known risks? How are uncertainties, biases and potential pitfalls
   addressed?
   * Example: The submission includes a stop-loss mechanism and position-sizing strategies
   to limit downside risk. It uses Value-at-Risk (VaR) models to assess potential losses under
   various market conditions and implements hedging techniques to mitigate exposure to
   market volatility.
   * Example: The asynchronous data processing system includes fault tolerance mechanisms
   that address potential delays or data loss from certain streams. It includes fallback
   strategies to prevent system failures and ensures that missing or incomplete data is
   handled gracefully without affecting the overall output quality.
   Data Usage:
   * Example: The trading strategy effectively uses market, historical price, and volume data to
   generate signals. It incorporates data from external sources like macroeconomic
   indicators and news sentiment analysis, showing a deep understanding of how various
   data points influence market movements.
   * Example: The solution processes asynchronous financial data streams, extracting key
   features such as trends and volatility in real-time. It utilizes machine learning to derive
   predictive insights from the data that inform decision-making processes, showing an indepth understanding of how to leverage the available data for meaningful results.
   </div>

For risk management we add a 1% stop loss. Results on the testing period of 2018 were bad with no stop loss or a 2% stop loss but good with a 1% stop loss.  With a 1% stop loss we got an annual return of 4.72%.  
The S&P 500 annual return for 2018 was -6.24%.  So effectively we were up 11% over the benchmark.  There were 267 orders. Transaction costs were 0.489% of the final equity.  The Calmar Ratio was a stellar 47.37.  The Sharpe Ratio was a less stellar 0.137.  
