from fraud_system.strategy.base_strategy import DecisionStrategy
from fraud_system.logger import Logger

class QuickStrategy(DecisionStrategy):
    def __init__(self):
        self.logger = Logger()

    def decide(self, txn):
        if txn["amount"] > 3000:
            self.logger.log("QuickStrategy marked fraud")
            return False
        return True
