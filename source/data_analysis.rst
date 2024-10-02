Data Insights
=============

We are daily trading SPY: buy, hold or flatten.

We use an exponential moving average indicator over the 20 prior business days.

In terms of availability we find that data is available for news feed Tiingo from 16MAY23 to 26SEP24.  We pull this data and take the log returns.  The distribution of SPY log returns is visualized as follows:

.. image:: spy_logreturn_ecdf.png
   :width: 600

We can see that SPY log return is roughly normal centered slight above 0 so all things considered it is a bit more than 50% chance of an up-move.  Hence for sentiment scores we might center a buy/sell signal slightly above the mean of the raw sentiment score.

We add as features for LLM input the RSI, EMA and Momentum Percent indicators. We see these together with SPY in the following display:

.. image:: spy_with_indicators.png
   :width: 700
