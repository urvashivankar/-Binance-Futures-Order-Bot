import argparse
import sys
from src.market_orders import place_market_order
from src.limit_orders import place_limit_order
from src.advanced.stop_limit import place_stop_limit_order
from src.advanced.oco import place_oco_order
from src.advanced.twap import run_twap
from src.advanced.grid_strategy import run_grid_strategy
from src.logger import logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Order Bot CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Market Order
    market_parser = subparsers.add_parser("market", help="Place a market order")
    market_parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
    market_parser.add_argument("side", choices=["BUY", "SELL"], help="Order side")
    market_parser.add_argument("quantity", type=float, help="Order quantity")

    # Limit Order
    limit_parser = subparsers.add_parser("limit", help="Place a limit order")
    limit_parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
    limit_parser.add_argument("side", choices=["BUY", "SELL"], help="Order side")
    limit_parser.add_argument("quantity", type=float, help="Order quantity")
    limit_parser.add_argument("price", type=float, help="Order price")

    # Stop-Limit Order
    stop_limit_parser = subparsers.add_parser("stop-limit", help="Place a stop-limit order")
    stop_limit_parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
    stop_limit_parser.add_argument("side", choices=["BUY", "SELL"], help="Order side")
    stop_limit_parser.add_argument("quantity", type=float, help="Order quantity")
    stop_limit_parser.add_argument("price", type=float, help="Order price")
    stop_limit_parser.add_argument("stop_price", type=float, help="Stop price")

    # OCO Order
    oco_parser = subparsers.add_parser("oco", help="Place an OCO (TP/SL) order")
    oco_parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
    oco_parser.add_argument("side", choices=["BUY", "SELL"], help="Position side")
    oco_parser.add_argument("quantity", type=float, help="Order quantity")
    oco_parser.add_argument("tp_price", type=float, help="Take profit price")
    oco_parser.add_argument("sl_price", type=float, help="Stop loss price")

    # TWAP Strategy
    twap_parser = subparsers.add_parser("twap", help="Run TWAP strategy")
    twap_parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
    twap_parser.add_argument("side", choices=["BUY", "SELL"], help="Order side")
    twap_parser.add_argument("total_quantity", type=float, help="Total quantity")
    twap_parser.add_argument("duration_min", type=float, help="Duration in minutes")
    twap_parser.add_argument("num_chunks", type=int, help="Number of chunks")

    # Grid Strategy
    grid_parser = subparsers.add_parser("grid", help="Run Grid strategy")
    grid_parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
    grid_parser.add_argument("lower_price", type=float, help="Lower price boundary")
    grid_parser.add_argument("upper_price", type=float, help="Upper price boundary")
    grid_parser.add_argument("num_grids", type=int, help="Number of grids")
    grid_parser.add_argument("quantity", type=float, help="Quantity per grid")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    try:
        if args.command == "market":
            place_market_order(args.symbol, args.side, args.quantity)
        elif args.command == "limit":
            place_limit_order(args.symbol, args.side, args.quantity, args.price)
        elif args.command == "stop-limit":
            place_stop_limit_order(args.symbol, args.side, args.quantity, args.price, args.stop_price)
        elif args.command == "oco":
            place_oco_order(args.symbol, args.side, args.quantity, args.tp_price, args.sl_price)
        elif args.command == "twap":
            run_twap(args.symbol, args.side, args.total_quantity, args.duration_min, args.num_chunks)
        elif args.command == "grid":
            run_grid_strategy(args.symbol, args.lower_price, args.upper_price, args.num_grids, args.quantity)
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
