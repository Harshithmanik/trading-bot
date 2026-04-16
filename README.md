# Binance Futures Testnet Trading Bot

Simple CLI bot to place `MARKET` and `LIMIT` orders (`BUY`/`SELL`) on Binance Futures Testnet using `python-binance`.

## Project Structure

```text
trading_bot/
  bot/
    client.py
    orders.py
    validators.py
    logging_config.py
  cli.py
  README.md
  requirements.txt
```

## Setup

1. Create and activate virtual env (recommended):

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add Binance Futures Testnet API keys as environment variables:

```powershell
$env:BINANCE_TESTNET_API_KEY="your_key_here"
$env:BINANCE_TESTNET_API_SECRET="your_secret_here"
```

For cmd:

```cmd
set BINANCE_TESTNET_API_KEY=your_key_here
set BINANCE_TESTNET_API_SECRET=your_secret_here
```

Testnet base used by bot:
`https://testnet.binancefuture.com`

## Run

### MARKET order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### LIMIT order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 80000
```

## Notes

- Bot prints order summary before placing.
- After order, it prints `orderId`, `status`, `executedQty`, and `avgPrice` (if available).
- Basic success/failure message is shown in CLI.
- Logs go to `trading_bot.log` (API request/response/errors).
- Input checks are simple (`symbol`, `side`, `type`, `qty`, and `price` for LIMIT).
