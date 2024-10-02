FinBert
-------

We use FinBert to get a vector of negative, neutral and positive sentiment adding up to 1.

We do not fine-tune FinBert for this exercise.  However, we did receive this warning from the implementation, which could be addressed with further effort:

     *The classifier layers of TFBertForSequenceClassification were not initialized from the model checkpoint at ProsusAI/finbert and are newly initialized. You should probably TRAIN this model on a down-stream task to be able to use it for predictions and inference.*
