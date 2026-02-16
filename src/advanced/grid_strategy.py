from ..limit_orders import place_limit_order
from ..logger import logger

def run_grid_strategy(symbol, lower_price, upper_price, num_grids, quantity_per_grid):
    """
    Executes a basic Grid trading strategy by placing limit orders at fixed intervals.
    """
    if num_grids <= 1:
        logger.error("Number of grids must be greater than 1.")
        return

    lower_price = float(lower_price)
    upper_price = float(upper_price)
    grid_size = (upper_price - lower_price) / (num_grids - 1)

    logger.info(f"Starting Grid Strategy for {symbol}: {lower_price} to {upper_price} with {num_grids} grids.")

    orders = []
    for i in range(num_grids):
        price = lower_price + (i * grid_size)
        
        # Simple logic: Place both buy and sell orders at each level (or alternate)
        # For a basic demo, we'll just place limit orders.
        # Real grid bots are more complex and manage state.
        logger.info(f"Placing grid order at {price:.2f}...")
        
        # For demonstration, we'll place a BUY at the bottom half and SELL at the top half
        side = "BUY" if i < (num_grids / 2) else "SELL"
        
        resp = place_limit_order(symbol, side, quantity_per_grid, round(price, 2))
        if resp:
            orders.append(resp)

    logger.info(f"Placed {len(orders)} grid orders successfully.")
    return orders

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 6:
        symbol = sys.argv[1]
        lower_price = sys.argv[2]
        upper_price = sys.argv[3]
        num_grids = int(sys.argv[4])
        quantity = sys.argv[5]
        run_grid_strategy(symbol, lower_price, upper_price, num_grids, quantity)
    else:
        print("Usage: python -m src.advanced.grid_strategy <SYMBOL> <LOWER_PRICE> <UPPER_PRICE> <NUM_GRIDS> <QUANTITY>")
