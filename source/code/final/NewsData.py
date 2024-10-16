# region imports
from AlgorithmImports import *
# endregion

class NewsData():
    def __init__(self, symbol, span = 100):
        self.symbol = symbol
        self.window = RollingWindow[float](span)  
