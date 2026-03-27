class StrategyManager:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, s):
        self.strategy = s

    def run(self, txn):
        return self.strategy.decide(txn)
