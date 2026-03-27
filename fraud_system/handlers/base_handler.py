from fraud_system.logger import Logger

class Handler:
    def __init__(self):
        self.next = None
        self.logger = Logger()

    def set_next(self, next_handler):
        self.next = next_handler
        return next_handler

    def handle(self, txn):
        if self.next:
            return self.next.handle(txn)
        return True
