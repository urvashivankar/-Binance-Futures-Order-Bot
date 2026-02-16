from .client import BinanceClient
from .validation import validate_symbol, validate_quantity, validate_side
from .logger import logger

def place_market_order(symbol, side, quantity):
    
    if not validate_symbol(symbol) or not validate_side(side) or not validate_quantity(quantity):
        logger.error("Market order validation failed.")
        return None

    client = BinanceClient()
    logger.info(f"Placing MARKET {side} order for {quantity} {symbol}...")
    
    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type='MARKET',
        quantity=quantity
    )

    if response:
        logger.info(f"Market order placed successfully: OrderID {response.get('orderId')}")
    else:
        logger.error("Failed to place market order.")
    
    return response

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 4:
        symbol = sys.argv[1]
        side = sys.argv[2]
        quantity = sys.argv[3]
        place_market_order(symbol, side, quantity)
    else:
        print("Usage: python -m src.market_orders <SYMBOL> <SIDE> <QUANTITY>")
