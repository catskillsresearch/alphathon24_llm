# region imports
from AlgorithmImports import *
# endregion

from enum import StrEnum

class NewsFeed(StrEnum):
    TIINGO = "Tiingo"
    BENZINGA = "Benzinga"
    ASKNEWS = "AskNews"

class SentimentAnalyzer(StrEnum):
    OPENAI = "OpenAI"
    FINBERT = "FinBert"

class TimeSeriesForecaster(StrEnum):
    CHRONOST5 = "Chronos-T5"
    KALMANFILTER = "Kalman Filter"

class Observable(StrEnum):
    PRICE = "Price"
    LOGRETURN = "Log Return"

class Indicators(StrEnum):
    EMA = "Exponential Moving Average"
    MOMENTUMPCT = "Momentum Percent"
    RSI = "Relative Strength Index"

class Trader(StrEnum):
    OPENAI = "OpenAI based on forecast, sentiment and indicators"
    RULES = "Simple rules trader based on forecast and sentiment"
    NN = "Neural net trader based on forecast, sentiment and indicators"
