from typing import Any, Dict

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.logging_config import setup_logger


logger = setup_logger("trading_bot.orders")


def place_order(
    client,
    sym: str,
    side: str,
    ord_type: str,
    qty: float,
    price: float | None = None,
) -> Dict[str, Any]:
    params = {
        "symbol": sym,
        "side": side,
        "type": ord_type,
        "quantity": qty,
    }

    if ord_type == "LIMIT":
        if price is None:
            raise ValueError("price is required for LIMIT orders")
        params["price"] = price
        params["timeInForce"] = "GTC"

    logger.info("futures_create_order request: %s", params)
    try:
        res = client.futures_create_order(**params)
        logger.info("futures_create_order response: %s", res)
        return res
    except BinanceAPIException as e:
        logger.error("Binance API error: %s", str(e))
        raise
    except BinanceRequestException as e:
        logger.error("Binance request/network error: %s", str(e))
        raise
    except Exception as e:
        logger.error("Unexpected error while placing order: %s", str(e))
        raise


def order_short_view(res: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "orderId": res.get("orderId"),
        "status": res.get("status"),
        "executedQty": res.get("executedQty"),
        "avgPrice": res.get("avgPrice"),
    }
