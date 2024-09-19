# Using Large Language Models (LLMs) in Investment

## Goal

Participants are tasked with leveraging Large Language Models (LLMs) and alternative data to
outperform the S&P 500. The goal is to demonstrate how LLMs can be innovatively used to
extract insights and forecast future returns more effectively than simpler methods using the
same data inputs.

Using LLMs with and without alternative data, your study should demonstrate how LLMs can be leveraged in innovative ways to extract insights and forecast future returns in ways that are incrementally and demonstrably better as compared to simpler techniques with the same data inputs.

The submissions will be evaluated based on the creativity demonstrated in proving or disproving the value of LLMs in time series forecasting, the rigorousness of the methodological comparison including risk management of known investment styles and realistic market impact assumptions, as well as the practical usefulness of the output for investment management.

The judges will focus on a breadth of performance and risk metrics for each strategy in an out-of-sample data.

The judges will also determine whether the submitted strategies were data-mined for the out-of-sample period to assess robustness.

Finally, judges will use QuantConnect’s strategy summarizing and attribution tools to assess participant submissions.

## Demonstration projects

* [Loading and training Chronos-T5 model](https://www.quantconnect.com/docs/v2/writing-algorithms/machine-learning/hugging-face/popular-models/chronos-t5#03-Load-Pre-Trained-Model)
* [Loading Finbert tutorial](https://www.quantconnect.com/docs/v2/writing-algorithms/machine-learning/hugging-face/popular-models/finbert#03-Load-Pre-Trained-Model)

## Data and time period

Participants are required to train their strategies on historical data up to 12/31/2019. Your analysis and inputs in the LLMs cannot use information post that date (this will be audited by QuantConnect, SQA, and the judges). QuantConnect will hold out data for an out-of-sample analysis for assessing the submissions.


## Details

Objective: Utilize LLMs, with or without alternative data, to devise investment strategies
that can outperform the S&P 500 benchmark.
Data and Infrastructure:
○ Access to historical financial data and alternative datasets provided by
QuantConnect.
○ Strategies must be trained on historical data up to December 31, 2019.
○ Data from January 1, 2020, to the present will be reserved by QuantConnect as
the out-of-sample period for evaluating submissions. Participants must provide all
alternative data needed for evaluating their submissions during this period.
○ Additional benchmarks may be considered depending on the availability of
alternative data used by participants.
Evaluation Criteria:
○ Creativity in employing LLMs for time series forecasting.
○ Rigor in methodological comparison, including risk management and realistic
market impact assumptions.
○ Practical utility of the outputs for investment management.
○ Emphasis on performance and risk metrics during the out-of-sample period.
○ Assessment of strategies’ robustness to ensure they are not merely tailored to
the out-of-sample period.
○ Critical evaluation of forward-looking bias in pretrained LLMs, recommending that
all data submitted to the model should be anonymized to prevent overfitting.
Key Points from the Zoom Call:
●
●
●
●
Baseline Portfolio for Comparison: The S&P 500 serves as the benchmark for
comparing portfolio performance.
QuantConnect Platform: QuantConnect is utilized for developing and testing
applications. It can be used exclusively or alongside tools like Google Colab.
Portfolio Strategy: Focus is on long-only portfolio strategies since the S&P 500 index is
the benchmark. Participants can choose any rebalancing frequency but must report
turnover and realistic net performance.
Technical Indicators and Analysis: Participants are permitted to use any technical
indicators as inputs to their models.●
●
●
Collaboration Tools: GitHub and other code-sharing tools are allowed for collaboration,
but repositories should be kept private during the competition period.
Significance of Transaction Costs: Transaction costs should be a significant
component of the evaluation of the submitted results, underscoring the importance of
cost management in real-world trading strategies.
Submission Details: Strategies must be accompanied by detailed documentation of the
methodology used, focusing on the innovative application of LLMs and their incremental
value over simpler models.
FAQ Section:
1. What is the objective function for scoring?
○ Answer: The objective function will focus on the innovative use of LLMs to
generate investment strategies that outperform the S&P 500 benchmark,
considering not only raw returns but also risk management, practical utility, and
robustness against overfitting.
2. What baseline portfolio should we use for comparison purposes?
○ Answer: The baseline portfolio for comparison will be the S&P 500 index.
Strategies should aim to outperform this benchmark.
3. How are portfolios built on QuantConnect, particularly with respect to monthly
rebalancing?
○ Answer: Portfolios on QuantConnect can be built using its robust API that allows
for setting rebalancing frequencies, including monthly. Users can script their
strategies using Python to specify rebalancing logic as part of the strategy
configuration.
4. Are all participants working with the same block of input data for the problem?
○ Answer: Yes, all participants will work with the same historical data set provided
up to December 31, 2019. This ensures uniformity in the testing environment and
fairness in the competition.
5. Can we use QuantConnect as an engine for demonstrating our application, or
could it be a Google Colab notebook?
○ Answer: Participants are encouraged to use QuantConnect as the primary
platform due to its integration with financial data and backtesting infrastructure.
However, they may use Google Colab or other tools for ancillary analyses or data
processing as needed.
6. What is the benchmark that we should start with to add on top of to show the
incremental value?
○ Answer: The benchmark to start with is the S&P 500. Any incremental value
should be demonstrated as an improvement over this index in terms of returns,
risk-adjusted returns, or other financial metrics.
7. How many teams will be selected for the final presentation?
○ Answer: The number of teams selected for the final presentation will depend on
the quality and innovation of the submissions. The exact number may be
determined by the judges closer to the end of the evaluation period.8. For collaboration between team members, should we just use QuantConnect, or
can we additionally use GitHub?
○ Answer: While QuantConnect is sufficient for developing and testing strategies,
teams are permitted to use GitHub for source code management and
collaboration. Repositories should remain private during the competition to
maintain integrity.
9. Can we make a public GitHub repo to show the code?
○ Answer: It is required to keep the GitHub repo private during the competition to
avoid sharing strategies prematurely. Public sharing may be done
post-competition.
10. Does QuantConnect have daily sentiment analysis indicators for the develop/test
period? What is the develop/test start and end date?
○ Answer: QuantConnect provides various data feeds, including sentiment
analysis indicators. The development period covers historical data until
December 31, 2019. Testing or out-of-sample evaluation starts from January 1,
2020.
11. Are there two or three benchmarks we should consider, and what are they?
○ Answer: The primary benchmark is the S&P 500. Additional benchmarks might
include specific sector indices or risk-adjusted performance metrics depending on
the strategies' focus.
12. Does QuantConnect have a library of technical indicators that we can apply to
each sample day, like RSI, moving average, etc.?
○ Answer: Yes, QuantConnect has a comprehensive library of technical indicators
like RSI, moving averages, and many others that can be applied to financial data
on a daily basis.
13. Is the final judgment based on evaluating portfolio out-of-sample stock returns,
net at transaction costs, shorting costs, and return attribution to factors?
○ Answer: Yes, the final judgment will consider out-of-sample performance,
including net returns accounting for transaction costs, shorting costs, and the
attribution of returns to specific factors or strategies employed. Participants need
to make sure or provide all the alternative data for that period that need to be
used to evaluate their submission. The organizers reserve the right to consider
other additional benchmarks in the evaluation (conditionally on the availability of
the alternative data used by the participants).
14. Can participants use any dataset provided by QuantConnect or from external
sources like Reddit?
○ Answer: Yes, participants can use any dataset that QuantConnect provides
access to, as well as external datasets like those from Reddit. The goal is to
explore innovative ways to leverage LLMs for financial forecasting, making the
most of the diverse datasets available. Hence, applying LLMs to successfully
analyze different types of data factors is valuable.
