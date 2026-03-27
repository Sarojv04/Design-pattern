import datetime

class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def log(self, message):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        text = f"[{timestamp}] {message}"

        # Save to console
        print("LOG:", text)

        # Save to memory
        self.logs.append(text)

        # Save to file
        with open("fraud_log.txt", "a") as f:
            f.write(text + "\n")
