import logging

logger = logging.getLogger(__name__)

def place_market_order(symbol, side, quantity):
    order = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
        "status": "FILLED"
    }

    logger.info(order)
    return order


def place_limit_order(symbol, side, quantity, price):
    order = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "status": "NEW"
    }

    logger.info(order)
    return order