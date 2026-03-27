from fraud_system.handlers.base_handler import Handler

class VelocityCheck(Handler):
    def handle(self, txn):
        if txn["count_last_hour"] > 5:
            msg = f"VelocityCheck: Too many transactions ({txn['count_last_hour']}) in the last hour"
            self.logger.log(msg)
            return False, msg
        return super().handle(txn)
