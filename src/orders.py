# src/orders.py

from binance.client import Client
from src.config import API_KEY, API_SECRET, TESTNET, BASE_URL
from src.utils import logger

class BinanceOrderManager:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET, testnet=TESTNET)
        if TESTNET:
            self.client.API_URL = BASE_URL + "/fapi/v1/"
        logger.info("✅ Binance Futures Client initialized for Testnet." if TESTNET else "✅ Binance Live Client initialized.")

    # --- Balance ---
    def get_account_balance(self, asset="USDT"):
        try:
            account_info = self.client.futures_account_balance()
            for item in account_info:
                if item['asset'] == asset:
                    return float(item['balance'])
            logger.warning(f"Asset {asset} not found in account balance.")
        except Exception as e:
            logger.critical(f"Error fetching balance: {e}")
        return None

    # --- Market Order ---
    def place_market_order(self, symbol, side, quantity):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Market order placed: {response}")
            return response
        except Exception as e:
            logger.critical(f"Error placing market order: {e}")
            return None

    # --- Limit Order ---
    def place_limit_order(self, symbol, side, quantity, price, time_in_force="GTC"):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce=time_in_force,
                quantity=quantity,
                price=price
            )
            logger.info(f"Limit order placed: {response}")
            return response
        except Exception as e:
            logger.critical(f"Error placing limit order: {e}")
            return None

    # --- Get Open Orders ---
    def get_open_orders(self, symbol=None):
        try:
            return self.client.futures_get_open_orders(symbol=symbol)
        except Exception as e:
            logger.critical(f"Error fetching open orders: {e}")
            return None

    # --- Cancel Order ---
    def cancel_order(self, symbol, order_id=None, client_order_id=None):
        try:
            response = self.client.futures_cancel_order(
                symbol=symbol,
                orderId=order_id,
                origClientOrderId=client_order_id
            )
            logger.info(f"Order cancelled: {response}")
            return response
        except Exception as e:
            logger.critical(f"Error cancelling order: {e}")
            return None
