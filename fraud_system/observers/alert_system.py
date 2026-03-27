class AlertSystem:
    def __init__(self):
        self.observers = []

    def add(self, obs):
        self.observers.append(obs)

    def send(self, msg):
        for obs in self.observers:
            obs.notify(msg)
