from fraud_system.handlers.base_handler import Handler

class AmountCheck(Handler):
    def handle(self, txn):
        if txn["amount"] > 5000:
            msg = f"AmountCheck: Transaction amount {txn['amount']} exceeds limit of 5000"
            self.logger.log(msg)
            return False, msg
        return super().handle(txn)
