from fraud_system.strategy.base_strategy import DecisionStrategy
from fraud_system.logger import Logger

class RuleBasedStrategy(DecisionStrategy):
    def __init__(self):
        self.logger = Logger()

    def decide(self, txn):
        amount = txn["amount"]
        country = txn["location"]
        count = txn["count_last_hour"]

        # -------------------------------------------
        # 6. Universal Activity Rule (ALL countries)
        # -------------------------------------------
        if count > 10:
            self.logger.log("RuleBasedStrategy: Very high activity across all countries")
            return False

        # -------------------------------------------
        # 5. Universal High Amount Rule
        # -------------------------------------------
        if amount > 8000:
            self.logger.log("RuleBasedStrategy: Universal rule -> very high amount flagged")
            return False

        # -------------------------------------------
        # 4. Very High Amount Risk
        # -------------------------------------------
        if amount > 7000:
            self.logger.log("RuleBasedStrategy: Very high amount (7000+) flagged")
            return False

        # -------------------------------------------
        # 3. High Frequency (8+)
        # -------------------------------------------
        if count > 8:
            self.logger.log("RuleBasedStrategy: High frequency transaction flagged")
            return False

        # -------------------------------------------
        # 1 and 2. Country-Specific Amount Rules
        # Large amounts + Medium-high amounts risk
        # -------------------------------------------

        # UK
        if country == "UK":
            if amount > 4000:
                self.logger.log("RuleBasedStrategy: Large UK amount flagged")
                return False
            if amount > 3000:
                self.logger.log("RuleBasedStrategy: Medium UK amount flagged")
                return False

        # India
        if country == "IN":
            if amount > 3000:
                self.logger.log("RuleBasedStrategy: Large India amount flagged")
                return False
            if amount > 2500:
                self.logger.log("RuleBasedStrategy: Medium India amount flagged")
                return False

        # US
        if country == "US":
            if amount > 4500:
                self.logger.log("RuleBasedStrategy: Large US amount flagged")
                return False
            if amount > 3500:
                self.logger.log("RuleBasedStrategy: Medium US amount flagged")
                return False

        # Canada
        if country == "CA":
            if amount > 3500:
                self.logger.log("RuleBasedStrategy: Large CA amount flagged")
                return False
            if amount > 2500:
                self.logger.log("RuleBasedStrategy: Medium CA amount flagged")
                return False

        # If no rule triggered
        return True

