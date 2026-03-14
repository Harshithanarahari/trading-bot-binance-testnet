import argparse
from orders import place_market_order, place_limit_order
from validators import validate_side, validate_order_type
import logging_config
import logging

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:

    validate_side(args.side)
    validate_order_type(args.type)

    print("Order Request Summary")
    print(args)

    if args.type == "MARKET":
        order = place_market_order(args.symbol, args.side, args.quantity)

    else:
        order = place_limit_order(args.symbol, args.side, args.quantity, args.price)

    print("Order Response:")
    print(order)

    logging.info(order)

except Exception as e:

    print("Order failed:", str(e))
    logging.error(str(e))