from binance.exceptions import BinanceAPIException
import logging

logger = logging.getLogger("trading_bot")

USE_MOCK = True

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

        # MOCK MODE (for submission/demo)
        if USE_MOCK:
            mock_response = {
                "orderId": "MOCK123456",
                "status": "FILLED",
                "executedQty": quantity,
                "avgPrice": price if price else "50000"
            }
            logger.info(f"Mock Order Response: {mock_response}")
            return mock_response

        #  REAL MODE
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"Order Response: {order}")
        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        return {"error": str(e)}

    except Exception as e:
        logger.error(f"General Error: {e}")
        return {"error": str(e)}