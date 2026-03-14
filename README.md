python-binance
Trading Bot – Binance Futures Testnet

Setup

1 Install Python
2 Install dependencies

pip install -r requirements.txt

3 Add Binance API credentials in client.py

Run examples

Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000