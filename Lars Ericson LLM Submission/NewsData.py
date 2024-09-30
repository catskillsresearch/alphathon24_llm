# region imports
from AlgorithmImports import *
# endregion

class NewsData():
    def __init__(self, symbol):
        self.symbol = symbol
        self.window = RollingWindow[float](252)  
