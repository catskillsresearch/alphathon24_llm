# region imports
from AlgorithmImports import *
# endregion

def aggregate_sentiment_scores(sentiment_scores):
    n = sentiment_scores.shape[0]

    # Generate exponentially increasing weights
    weights = np.exp(np.linspace(0, 1, n))

    # Normalize weights to sum to 1
    weights /= weights.sum()

    # Apply weights to sentiment scores
    weighted_scores = sentiment_scores * weights[:, np.newaxis]

    # Aggregate weighted scores by summing them
    aggregated_scores = weighted_scores.sum(axis=0)
        
    return aggregated_scores
