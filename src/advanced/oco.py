from ..client import BinanceClient
from ..validation import validate_symbol, validate_quantity, validate_side, validate_price
from ..logger import logger

def place_oco_order(symbol, side, quantity, tp_price, sl_price):
    """
    Simulates OCO by placing a Take Profit and a Stop Loss order.
    Note: Binance Futures does not have a native OCO endpoint like Spot.
    This implementation places two separate conditional orders.
    """
    if not (validate_symbol(symbol) and validate_side(side) and 
            validate_quantity(quantity) and validate_price(tp_price) and 
            validate_price(sl_price)):
        logger.error("OCO order validation failed.")
        return None

    client = BinanceClient()
    logger.info(f"Placing OCO {side} for {quantity} {symbol} (TP: {tp_price}, SL: {sl_price})...")
    
    # Opposite side for TP and SL
    opposite_side = "SELL" if side.upper() == "BUY" else "BUY"

    # Take Profit Market Order
    tp_response = client._send_request('POST', '/fapi/v1/order', params={
        'symbol': symbol.upper(),
        'side': opposite_side,
        'type': 'TAKE_PROFIT_MARKET',
        'stopPrice': str(tp_price),
        'closePosition': 'true'
    }, signed=True)

    # Stop Loss Market Order
    sl_response = client._send_request('POST', '/fapi/v1/order', params={
        'symbol': symbol.upper(),
        'side': opposite_side,
        'type': 'STOP_MARKET',
        'stopPrice': str(sl_price),
        'closePosition': 'true'
    }, signed=True)

    results = {
        'take_profit': tp_response,
        'stop_loss': sl_response
    }

    if tp_response and sl_response:
        logger.info(f"OCO orders placed successfully. TP ID: {tp_response.get('orderId')}, SL ID: {sl_response.get('orderId')}")
    else:
        logger.warning("One or more OCO orders failed to place.")
    
    return results

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 6:
        symbol = sys.argv[1]
        side = sys.argv[2]
        quantity = sys.argv[3]
        tp_price = sys.argv[4]
        sl_price = sys.argv[5]
        place_oco_order(symbol, side, quantity, tp_price, sl_price)
    else:
        print("Usage: python -m src.advanced.oco <SYMBOL> <SIDE> <QUANTITY> <TP_PRICE> <SL_PRICE>")
