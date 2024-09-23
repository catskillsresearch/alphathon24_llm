# Using Large Language Models (LLMs) in Investment

## Goal

* Use LLMs
* [Optional] Can use alternative data (sentiment)
* Forecast future returns and use this as an insight
* Outperform S&P 500
* Any rebalancing frequency
* Report turnover and realistic net performance

## Strategy constraints

* Long only

## Notional

$1B

## Sample period and training data

* Historical data up to 12/31/2019
* Data submitted to the model should be anonymized to prevent overfitting.
* May ingest technical indicators such as RSI and moving average as features

## Transaction cost model

* Accurate transaction cost model required

## Submission format

* Strategies
* Detailed documentation of the methodology used
* Show innovative application of LLMs and incremental value over simpler models

## Scoring

* S&P 500 benchmark
* Out-of-sample net returns accounting for
  * Transaction costs
  * Attribution of returns to specific factors or strategies employed
* Creativity demonstrated in proving or disproving the value of LLMs in time series forecasting
* Rigorousness of the methodological comparison including
  * Risk management of known investment styles
  * Realistic market impact assumptions
  * Practical usefulness of the output for investment management
* Performance (returns) on out of sample data
* Robustness against overfitting.
* Risk metrics (Sharpe, Calmar)
* Previsible
* Use of QC
* Participants should demonstrate how their LLM-based model outperforms the most relevant benchmark, ideally one that uses the same inputs but without the LLM component. This comparison will highlight the added value of the LLM.
* Checks to ensure model is not trained to out-of-sample period
* Other checks for forward-looking bias

## Code examples

* [Loading and training Chronos-T5 model](https://www.quantconnect.com/docs/v2/writing-algorithms/machine-learning/hugging-face/popular-models/chronos-t5#03-Load-Pre-Trained-Model)
* [Loading Finbert tutorial](https://www.quantconnect.com/docs/v2/writing-algorithms/machine-learning/hugging-face/popular-models/finbert#03-Load-Pre-Trained-Model)

## Solution approach

* Use Finbert to create sentiment signal as an exogenous factor
* Use Chronos T5 to predict next-day level and sentiment
* Challenge model: lower bound individual Kalman filters with sentiment exogenous, upper bound multivariate Kalman sentiment in/out
* Use next-day level and sentiment as insights for portfolio construction
* For simplicity, just weight S&P 500 constituents

Train against 30-day windows of returns and signals.
Prediction generates multiple samples of one day forward.
Ingest mean and standard deviation and some technical indicators such as RSI, momentum, moving average of the samples as insights for next day forecast.
Maybe train a next-day-forecaster which works on those summary statistics to forecast next day price and sentiment.
