from bot.client import fake_api_call
import logging
from bot.logging_config import *

def place_order(symbol, side, order_type, quantity, price=None):

    order_data = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "price": price
    }

    logging.info(f"Order Request: {order_data}")

    response = fake_api_call(order_data)

    logging.info(f"Order Response: {response}")

    return response