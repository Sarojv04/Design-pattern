from fraud_system.handlers.amount_check import AmountCheck
from fraud_system.handlers.location_check import LocationCheck
from fraud_system.handlers.velocity_check import VelocityCheck

def build_chain():
    h1 = AmountCheck()
    h2 = h1.set_next(LocationCheck())
    h3 = h2.set_next(VelocityCheck())
    return h1
