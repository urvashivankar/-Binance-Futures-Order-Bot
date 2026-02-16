from ..client import BinanceClient
from ..validation import validate_symbol, validate_quantity, validate_side, validate_price
from ..logger import logger

def place_stop_limit_order(symbol, side, quantity, price, stop_price, time_in_force='GTC'):
    """
    Validates and places a STOP_LIMIT order.
    """
    if not (validate_symbol(symbol) and validate_side(side) and 
            validate_quantity(quantity) and validate_price(price) and 
            validate_price(stop_price)):
        logger.error("Stop-Limit order validation failed.")
        return None

    client = BinanceClient()
    logger.info(f"Placing STOP_LIMIT {side} order for {quantity} {symbol} at {price} (Stop: {stop_price})...")
    
    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type='STOP', # STOP for futures implies stop-limit if price is provided
        quantity=quantity,
        price=price,
        stop_price=stop_price,
        time_in_force=time_in_force
    )

    if response:
        logger.info(f"Stop-Limit order placed successfully: OrderID {response.get('orderId')}")
    else:
        logger.error("Failed to place stop-limit order.")
    
    return response

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 6:
        symbol = sys.argv[1]
        side = sys.argv[2]
        quantity = sys.argv[3]
        price = sys.argv[4]
        stop_price = sys.argv[5]
        place_stop_limit_order(symbol, side, quantity, price, stop_price)
    else:
        print("Usage: python -m src.advanced.stop_limit <SYMBOL> <SIDE> <QUANTITY> <PRICE> <STOP_PRICE>")
