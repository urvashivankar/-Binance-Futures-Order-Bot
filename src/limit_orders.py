from .client import BinanceClient
from .validation import validate_symbol, validate_quantity, validate_side, validate_price
from .logger import logger

def place_limit_order(symbol, side, quantity, price, time_in_force='GTC'):
    if not (validate_symbol(symbol) and validate_side(side) and 
            validate_quantity(quantity) and validate_price(price)):
        logger.error("Limit order validation failed.")
        return None

    client = BinanceClient()
    logger.info(f"Placing LIMIT {side} order for {quantity} {symbol} at {price}...")
    
    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type='LIMIT',
        quantity=quantity,
        price=price,
        time_in_force=time_in_force
    )

    if response:
        logger.info(f"Limit order placed successfully: OrderID {response.get('orderId')}")
    else:
        logger.error("Failed to place limit order.")
    
    return response

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 5:
        symbol = sys.argv[1]
        side = sys.argv[2]
        quantity = sys.argv[3]
        price = sys.argv[4]
        place_limit_order(symbol, side, quantity, price)
    else:
        print("Usage: python -m src.limit_orders <SYMBOL> <SIDE> <QUANTITY> <PRICE>")
