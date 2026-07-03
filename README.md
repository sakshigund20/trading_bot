# Binance Futures Testnet Trading Bot

## Overview

This project is a Python CLI application that places BUY and SELL MARKET/LIMIT orders on the Binance Futures Testnet.

## Features

- Place MARKET Orders
- Place LIMIT Orders
- BUY and SELL Support
- CLI using argparse
- Input Validation
- Logging
- Exception Handling

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── README.md
├── requirements.txt
├── .env
```

## Installation

Clone the repository

```
git clone <repository-url>
```

Create Virtual Environment

```
python -m venv venv
```

Activate

Windows

```
venv\Scripts\activate
```

Install Dependencies

```
pip install -r requirements.txt
```

## Configure API

Create a `.env` file

```
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
BASE_URL=https://testnet.binancefuture.com
```

## Run MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run LIMIT Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

## Assumptions

- Uses Binance Futures Testnet.
- Python 3.x installed.
- Testnet API keys are configured.