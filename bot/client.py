from dotenv import load_dotenv

import os

from binance.client import Client

from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger("trading_bot.client")


def get_futures_client() -> Client:
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError(
            "Missing API keys. Set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET"
        )

    c = Client(api_key, api_secret)
    c.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    logger.info("Initialized Binance Futures Testnet client")
    return c
