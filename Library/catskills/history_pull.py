# region imports
from AlgorithmImports import *
# endregion

def history_pull():
    # QuantBook Analysis Tool 
    # For more information see [https://www.quantconnect.com/docs/v2/our-platform/research/getting-started]
    qb = QuantBook()
    universe = ['KO', 'PEP']
    symbols = []
    for eq in universe:
        item = qb.AddEquity(eq)
        symbols.append(item.symbol)
    # Define the start and end dates
    start_date = datetime(2019, 12, 1)  # Adjust this to the earliest date you want data from
    end_date = datetime(2019, 12, 31)
    # Get historical data for all securities from start_date to end_date
    history = qb.history(qb.Securities.Keys, start_date, end_date, Resolution.DAILY)
    history = history['close'].unstack(0)
    return qb, history
