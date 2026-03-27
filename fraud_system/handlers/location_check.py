from fraud_system.handlers.base_handler import Handler

class LocationCheck(Handler):
    def handle(self, txn):
        if txn["location"] not in ["US", "CA", "IN", "UK"]:
            msg = f"LocationCheck: Country '{txn['location']}' is not allowed"
            self.logger.log(msg)
            return False, msg
        return super().handle(txn)
