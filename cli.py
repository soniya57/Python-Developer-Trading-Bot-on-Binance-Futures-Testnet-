import argparse

from bot.orders import place_order
from bot.validators import validate_side, validate_type


parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:

    side = validate_side(args.side)
    order_type = validate_type(args.type)

    if order_type == "LIMIT" and args.price is None:
        raise ValueError("LIMIT orders require --price")

    print("\nOrder Summary")
    print("----------------")
    print(f"Symbol : {args.symbol}")
    print(f"Side   : {side}")
    print(f"Type   : {order_type}")
    print(f"Qty    : {args.quantity}")
    print(f"Price  : {args.price}")

    response = place_order(
        args.symbol,
        side,
        order_type,
        args.quantity,
        args.price,
    )

    print("\nSUCCESS\n")

    print("Order ID:", response.get("orderId"))
    print("Status:", response.get("status"))
    print("Executed Qty:", response.get("executedQty"))
    print("Average Price:", response.get("avgPrice"))

except Exception as e:
    print("\nFAILED")
    print(e)