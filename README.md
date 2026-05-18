# Trading Bot

Simple Python trading bot.

Features:
- BUY and SELL
- MARKET and LIMIT orders
- CLI support
- Logging
- Error handling

## Run MARKET Order

python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run LIMIT Order

python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000