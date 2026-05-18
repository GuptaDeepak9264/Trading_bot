import argparse
from bot.orders import place_order
from bot.validators import *

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

response = place_order(
    args.symbol,
    args.side.upper(),
    args.type.upper(),
    args.quantity,
    args.price
)

print("ORDER SUCCESS")
print(response)