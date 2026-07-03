from bot.logging_config import logger
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.client import get_client
from bot.logging_config import logger

client = get_client()


def place_order(symbol, side, order_type, quantity, price=None):
    """
    Place a MARKET or LIMIT order on Binance Futures Testnet.

    Args:
        symbol (str): Trading pair (e.g., BTCUSDT)
        side (str): BUY or SELL
        order_type (str): MARKET or LIMIT
        quantity (float): Order quantity
        price (float, optional): Price for LIMIT order

    Returns:
        dict: Binance API response
    """

    try:
        logger.info("========== ORDER REQUEST ==========")
        logger.info(f"Symbol: {symbol}")
        logger.info(f"Side: {side}")
        logger.info(f"Type: {order_type}")
        logger.info(f"Quantity: {quantity}")

        if order_type == "LIMIT":
            logger.info(f"Price: {price}")

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        else:
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        logger.info("========== ORDER RESPONSE ==========")
        logger.info(f"Order ID: {response.get('orderId')}")
        logger.info(f"Status: {response.get('status')}")
        logger.info(f"Executed Qty: {response.get('executedQty')}")
        logger.info(f"Average Price: {response.get('avgPrice')}")
        logger.info("===================================")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except BinanceRequestException as e:
        logger.error(f"Network Error: {e}")
        raise

    except Exception as e:
        logger.exception("Unexpected Error")
        raise