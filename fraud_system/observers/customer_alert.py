from fraud_system.observers.base_observer import Observer

class CustomerAlert(Observer):
    def notify(self, msg):
        print("Customer Alert:", msg)
