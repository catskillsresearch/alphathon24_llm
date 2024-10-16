# region imports
from AlgorithmImports import *
# endregion

import tensorflow as tf
from transformers import TFBertForSequenceClassification, BertTokenizer, set_seed
model_path = "ProsusAI/finbert"
tokenizer = BertTokenizer.from_pretrained(model_path, local_files_only=True)
model = TFBertForSequenceClassification.from_pretrained(model_path, local_files_only=True)

def finbert_score(headlines):
    article_text = '\n'.join(headlines)
    # Prepare the input sentences
    inputs = tokenizer(article_text, padding=True, truncation=True, return_tensors='tf')
    # Get the model outputs
    outputs = model(**inputs)
    # Apply softmax to the outputs to get probabilities
    scores = tf.nn.softmax(outputs.logits, axis=-1).numpy()
    # negative, neutral, positive
    return scores[0]
