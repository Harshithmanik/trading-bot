import argparse
import sys

from bot.client import get_futures_client
from bot.orders import order_short_view, place_order
from bot.validators import (
    validate_price,
    validate_qty,
    validate_side,
    validate_symbol,
    validate_type,
)


def get_args():
    p = argparse.ArgumentParser(description="Binance Futures Testnet trading bot")
    p.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    p.add_argument("--side", required=True, help="BUY or SELL")
    p.add_argument("--type", required=True, help="MARKET or LIMIT")
    p.add_argument("--qty", required=True, help="Order quantity")
    p.add_argument("--price", help="Price for LIMIT only")
    return p.parse_args()


def main():
    try:
        cli_inp = get_args()

        sym = validate_symbol(cli_inp.symbol)
        side = validate_side(cli_inp.side)
        ord_type = validate_type(cli_inp.type)
        qty = validate_qty(cli_inp.qty)

        px = None
        if ord_type == "LIMIT":
            if cli_inp.price is None:
                raise ValueError("--price is required when --type LIMIT")
            px = validate_price(cli_inp.price)
        elif cli_inp.price is not None:
            print("warning: --price ignored for MARKET order")

        print("\nOrder Summary")
        print(f"symbol : {sym}")
        print(f"side   : {side}")
        print(f"type   : {ord_type}")
        print(f"qty    : {qty}")
        if px is not None:
            print(f"price  : {px}")

        c = get_futures_client()
        res = place_order(c, sym, side, ord_type, qty, px)
        v = order_short_view(res)

        print("\nOrder Response")
        print(f"orderId     : {v.get('orderId')}")
        print(f"status      : {v.get('status')}")
        print(f"executedQty : {v.get('executedQty')}")
        if v.get("avgPrice") not in (None, "", "0.00000"):
            print(f"avgPrice    : {v.get('avgPrice')}")

        print("\nSUCCESS: Order placed.\n")
    except Exception as e:
        print(f"\nFAILED: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
