import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY", "")
API_SECRET = os.getenv("BINANCE_API_SECRET", "")

BASE_URL = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")

LOG_FILE = os.getenv("LOG_FILE", "bot.log")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

def validate_config():
    if not API_KEY or not API_SECRET:
        print("WARNING: BINANCE_API_KEY or BINANCE_API_SECRET not found in environment variables.")
        return False
    return True
