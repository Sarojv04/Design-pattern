from fraud_system.observers.base_observer import Observer

class AdminAlert(Observer):
    def notify(self, msg):
        print("Admin Alert:", msg)
