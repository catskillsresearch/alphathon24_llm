Overall design and process flow
===============================

The following display shows the overall design and process flow, with choices made:

.. image:: process_flow.png
  :width: 700

In coming up with design we considered choices for a variety of design elements:

* **News feed**.  Choices are Benzinga, Tiingo and AskNews, which is an off-QuantConnect (QC) choice we know about from another competition.  We didn't find any articles in Benzinga on QC.  Tiingo gives fragments of articles. We elected to use Tiingo.

* **Sentiment Analyzer**. QC provides a bag of words sentiment analysis approach which uses a trailing cumulative sum score based on the prior 100 days of news, and Finbert.  We could also have used OpenAI for sentiment analysis.  We chose Finbert, applied to the prior day's news for SPY.

* **Time series forecaster (coarse)**.  Alternatives were Chronos-T5 provided on QC and Kalman Filter.  With more time we would have added Kalman Filter as a benchmark.  We chose Chronos-T5.

* **Observable**.  Price is intuitive but log return is stationary.  There may be problems with Chronos-T5 and Kalman on non-positive quantities.  We chose price, with the understanding that Chronos-T5 may do appropriate transformations under the hood either explainably by design or unexplainably as a consequence of training.  We don't retrain or fine tune Chronos-T5.  That is a hyperparameter in itself: We chose not to fine-tune.

* **Indicators**.  Organizers suggested adding indicators as features for training.  We don't train, but provide the indicators to ChatGPT.  We use the suggested indicators, RSI, EMA and MOMP.  There are many more that could be added, so that is a hyperparameter.

* **Times series forecaster (refine)**.  We use ChatGPT with sentiment, indicators and initial forecast to refine the forecast of next day price.

* **Trader**.  The trading rule is that if tomorrow's forecast price is greater than today's, go long, otherwise flatten.

To avoid performance issues in the algo, for each backtest we pre-computed the FinBert, Chronos-T5 and OpenAI results and saved these to ObjectStore for use in the algo.  These steps are shown in the research Jupyter notebook.
