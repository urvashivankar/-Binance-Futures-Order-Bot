# Binance Futures Trading Bot

A high-performance CLI bot for trading USDT-M Futures on Binance. This tool supports various order types and strategies like TWAP and Grid trading, with a core focus on reliability and execution speed.

## Features

- **Order Types:** Market, Limit, Stop-Limit, and OCO (Take-Profit/Stop-Loss).
- **Strategies:** 
  - **TWAP**: Algorithmically splits large orders into smaller chunks to minimize slippage.
  - **Grid Trading**: Automates buy-low/sell-high execution within a price range.
- **Reliability:** 
  - Full input validation for symbols, quantities, and prices.
  - Persistent HTTP sessions for low-latency API communication.
  - Detailed logging of all executions and error responses.
- **Testing:** Comprehensive unit test suite covering core API logic and validation.

## Technical Architecture

The bot is designed with a modular structure for easy maintenance:
- `bot.py`: Primary CLI entry point.
- `src/client.py`: Handles authenticated communication with Binance.
- `src/validation.py`: Data integrity and parameter checking.
- `src/advanced/`: Implementations for complex strategies.

## Setup

### Prerequisites
- Python 3.8+
- Binance API Key and Secret (Testnet keys recommended for first-time use)

### Installation
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your environment:
   Create a `.env` file in the root directory (refer to `.env.example`):
   ```env
   BINANCE_API_KEY=your_key_here
   BINANCE_API_SECRET=your_secret_here
   BINANCE_BASE_URL=https://testnet.binancefuture.com
   ```

## Usage Examples

### Basic Orders
```bash
# Market Buy
python bot.py market BTCUSDT BUY 0.01

# Limit Sell
python bot.py limit BTCUSDT SELL 0.01 45000
```

### Advanced Orders
```bash
# Stop-Limit
python bot.py stop-limit BTCUSDT BUY 0.1 46000 45500

# OCO (Take-Profit @ 48k, Stop-Loss @ 42k)
python bot.py oco BTCUSDT BUY 0.1 48000 42000
```

### Strategies
```bash
# TWAP (1 BTC over 10 minutes in 5 chunks)
python bot.py twap BTCUSDT BUY 1.0 10 5

# Grid (5 grids between 40k and 50k)
python bot.py grid BTCUSDT 40000 50000 5 0.01
```

## Development & Testing
Run the test suite to verify the logic:
```bash
pytest
```
All logs are saved to `bot.log` for debugging and execution tracking.

---
**Note**: This bot is for educational purposes. Use at your own risk. Always test on Testnet first.
