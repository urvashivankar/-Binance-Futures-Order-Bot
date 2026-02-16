import re
import math
from .logger import logger

def validate_symbol(symbol):
    if not isinstance(symbol, str) or not symbol:
        logger.error(f"Invalid symbol format: {symbol}")
        return False
    
    if not re.match(r'^[A-Z0-9]{3,}$', symbol.upper()) or symbol.isdigit():
        logger.error(f"Symbol {symbol} is invalid or numeric-only.")
        return False
    
    return True

def validate_quantity(quantity):
    try:
        q = float(quantity)
        if not math.isfinite(q) or q <= 0:
            logger.error(f"Quantity must be a positive finite number: {quantity}")
            return False
        return True
    except (ValueError, TypeError):
        logger.error(f"Invalid quantity format: {quantity}")
        return False

def validate_price(price):
    try:
        p = float(price)
        if not math.isfinite(p) or p <= 0:
            logger.error(f"Price must be a positive finite number: {price}")
            return False
        return True
    except (ValueError, TypeError):
        logger.error(f"Invalid price format: {price}")
        return False

def validate_side(side):
    if not isinstance(side, str) or side.upper() not in ["BUY", "SELL"]:
        logger.error(f"Invalid side: {side}. Must be BUY or SELL.")
        return False
    return True
