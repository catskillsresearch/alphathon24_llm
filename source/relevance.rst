Relevance and novelty
=====================

The relevance here is to kick the tires on three kinds of LLM application:

* Sentiment analysis (FinBert)
* Univariate statistical time series forecasting (Chronos-T5)
* "Human judgment" style time series forecasting with indicators (ChatGPT)

Given an estimate of next day's price we implement a simple long-only buy, hold or flatten strategy with a stop loss downside risk mitigator.  There is nothing novel in the strategy.  The novelty is in employing the above 3 distinctive LLM applications together to achieve a better forecasting result on tomorrow's open.  This ensemble can be challenged and improved on in hoped-for future work.
