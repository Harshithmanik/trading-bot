def validate_symbol(sym: str) -> str:
    if not sym:
        raise ValueError("symbol is required")
    sym = sym.strip().upper()
    if len(sym) < 6:
        raise ValueError("symbol looks too short")
    return sym


def validate_side(side: str) -> str:
    val = (side or "").strip().upper()
    if val not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    return val


def validate_type(ord_type: str) -> str:
    val = (ord_type or "").strip().upper()
    if val not in ("MARKET", "LIMIT"):
        raise ValueError("type must be MARKET or LIMIT")
    return val


def validate_qty(qty) -> float:
    try:
        q = float(qty)
    except Exception as e:
        raise ValueError("qty must be a number") from e
    if q <= 0:
        raise ValueError("qty must be > 0")
    return q


def validate_price(price) -> float:
    try:
        p = float(price)
    except Exception as e:
        raise ValueError("price must be a number") from e
    if p <= 0:
        raise ValueError("price must be > 0")
    return p
