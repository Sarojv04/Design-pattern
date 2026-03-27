from fraud_system.handlers.build_chain import build_chain
from fraud_system.strategy.strategy_manager import StrategyManager
from fraud_system.strategy.rule_based_strategy import RuleBasedStrategy
from fraud_system.observers.alert_system import AlertSystem
from fraud_system.observers.customer_alert import CustomerAlert
from fraud_system.observers.admin_alert import AdminAlert
from fraud_system.logger import Logger

def get_user_input():
    print("\nEnter transaction information:")
    amount = float(input("Enter amount: "))
    location = input("Enter location (US/CA/IN/UK): ")
    count = int(input("Enter number of transactions in last hour: "))

    return {
        "amount": amount,
        "location": location,
        "count_last_hour": count
    }

def main():
    logger = Logger()

    # Build pipeline (Chain of Responsibility)
    pipeline = build_chain()

    # Choose Strategy
    manager = StrategyManager(RuleBasedStrategy())

    # Build Alert System (Observer Pattern)
    alerts = AlertSystem()
    alerts.add(CustomerAlert())
    alerts.add(AdminAlert())

    # Collect transaction info
    txn = get_user_input()

    logger.log("Starting fraud checks...")

    # ------------------------------
    # Stage 1 — Validation Pipeline
    # ------------------------------
    result = pipeline.handle(txn)

    # Handler returned (False, "reason")
    if isinstance(result, tuple) and result[0] is False:
        reason = result[1]

        alerts.send(f"Transaction blocked. Reason: {reason}")
        return

    # ------------------------------
    # Stage 2 — Strategy Detection
    # ------------------------------
    if not manager.run(txn):
        alerts.send("Transaction marked fraudulent by detection strategy")
        return

    # ------------------------------
    # Final Decision
    # ------------------------------
    logger.log("Transaction approved")
    print("\nTransaction is safe and approved.")

if __name__ == "__main__":
    main()
