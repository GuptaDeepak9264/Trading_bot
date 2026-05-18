import random

def fake_api_call(data):

    return {
        "orderId": random.randint(100000,999999),
        "status": "FILLED",
        "executedQty": data["quantity"],
        "avgPrice": "68000"
    }