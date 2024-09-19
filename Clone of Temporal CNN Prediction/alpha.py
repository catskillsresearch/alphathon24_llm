# QUANTCONNECT.COM - Democratizing Finance, Empowering Individuals.
# Lean Algorithmic Trading Engine v2.0. Copyright 2020 QuantConnect Corporation.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

#region imports
from AlgorithmImports import *
from MyTemporalCNN import MyTemporalCNN, Direction, input_vars
import math
#endregion

class CNNAlphaModel(AlphaModel):
    def __init__(self, algorithm):
        # retrain our model periodically
        algorithm.train(
            algorithm.date_rules.month_start(), 
            algorithm.time_rules.midnight, 
            self.train_model)

        self.algorithm = algorithm
        self.months = 0
        self.day = 0
        self.training_complete = False

    def update(self, algorithm, slice):
        for symbol in set(slice.splits.keys()) | set(slice.dividends.keys()):
            security = algorithm.securities[symbol]
            security['model'].train(self.get_data_frame(security)[input_vars])

        if algorithm.is_warming_up or not self.training_complete or self.day == algorithm.time.day:
            if not self.training_complete:
                self.train_model()
            return []

        self.day = algorithm.time.day
        insights = []

        for symbol in algorithm.securities.keys():
            security = algorithm.securities[symbol]
            symbol_df = self.get_data_frame(security).tail(15)
            prediction, confidence = security['model'].predict(symbol_df)
            
            if not math.isnan(confidence) and confidence > .55:
                if prediction == Direction.UP:
                    insights.append(Insight.price(symbol, timedelta(days=5), InsightDirection.UP, weight=confidence))
                elif prediction == Direction.DOWN:
                    insights.append(Insight.price(symbol, timedelta(days=5), InsightDirection.DOWN, weight=confidence))
            elif algorithm.live_mode:
                algorithm.log(f'Confidence for {symbol}: {confidence} > .55')

        return insights

    def on_securities_changed(self, algorithm, changes):
        for added in changes.added_securities:
            self.init_security_data(algorithm, added)
            self.training_complete = False

        for removed in changes.removed_securities:
            self.dispose_security_data(algorithm, removed)
       
    def train_model(self):
        '''Feed in past data to train our models'''
        if self.months % 3 != 0:
            return

        for symbol in self.algorithm.securities.keys():
            security = self.algorithm.securities[symbol]
            security['model'].train(self.get_data_frame(security)[input_vars])
        
        self.months += 1
        self.training_complete = True

    def init_security_data(self, algorithm, security):
        security['window'] = RollingWindow[TradeBar](500)
        security['consolidator'] = TradeBarConsolidator(timedelta(1))
        security['consolidator'].data_consolidated += lambda sender, bar: security['window'].add(bar)
        security['model'] = MyTemporalCNN()

        hist = algorithm.history[TradeBar](security.symbol, 500, Resolution.DAILY, data_normalization_mode=DataNormalizationMode.SCALED_RAW)
        for bar in hist:
            security['consolidator'].update(bar)

        algorithm.subscription_manager.add_consolidator(security.symbol, security['consolidator'])

    def dispose_security_data(self, algorithm, security):
        security['consolidator'].data_consolidated -= lambda sender, bar: security['window'].add(bar)
        algorithm.subscription_manager.remove_consolidator(security.symbol, security['consolidator'])
        security['window'].reset()

    def get_data_frame(self, security):
        return self.algorithm.pandas_converter.get_data_frame[TradeBar](security['window']).iloc[::-1]
