import time
from ..market_orders import place_market_order
from ..logger import logger

def run_twap(symbol, side, total_quantity, duration_minutes, num_chunks):
    """
    Executes a TWAP strategy by splitting a total quantity into smaller market orders.
    """
    if num_chunks <= 0:
        logger.error("Number of chunks must be greater than 0.")
        return

    chunk_quantity = float(total_quantity) / num_chunks
    interval_seconds = (duration_minutes * 60) / num_chunks

    logger.info(f"Starting TWAP: {total_quantity} {symbol} {side} over {duration_minutes}m in {num_chunks} chunks.")
    
    for i in range(num_chunks):
        logger.info(f"TWAP Chunk {i+1}/{num_chunks}: Placing order for {chunk_quantity}...")
        place_market_order(symbol, side, chunk_quantity)
        
        if i < num_chunks - 1:
            logger.info(f"Waiting {interval_seconds} seconds for next chunk...")
            time.sleep(interval_seconds)

    logger.info("TWAP execution completed.")

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 6:
        symbol = sys.argv[1]
        side = sys.argv[2]
        total_quantity = sys.argv[3]
        duration_minutes = float(sys.argv[4])
        num_chunks = int(sys.argv[5])
        run_twap(symbol, side, total_quantity, duration_minutes, num_chunks)
    else:
        print("Usage: python -m src.advanced.twap <SYMBOL> <SIDE> <TOTAL_QUANTITY> <DURATION_MIN> <NUM_CHUNKS>")
