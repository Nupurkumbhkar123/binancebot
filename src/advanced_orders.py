# src/advanced_orders.py

from src.orders import BinanceOrderManager
from src.utils import logger

class AdvancedOrderManager(BinanceOrderManager):

    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price, time_in_force="GTC"):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce=time_in_force
            )
            logger.info(f"Stop-Limit order placed: {response}")
            return response
        except Exception as e:
            logger.critical(f"Error placing stop-limit order: {e}")
            return None

    def place_take_profit_limit_order(self, symbol, side, quantity, price, stop_price, time_in_force="GTC"):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="TAKE_PROFIT",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce=time_in_force
            )
            logger.info(f"Take-Profit-Limit order placed: {response}")
            return response
        except Exception as e:
            logger.critical(f"Error placing take-profit-limit order: {e}")
            return None

    def simulate_oco_order(self, symbol, side, quantity, take_profit_price, stop_loss_price):
        try:
            take_profit = self.place_take_profit_limit_order(symbol, side, quantity, take_profit_price, take_profit_price)
            stop_loss = self.place_stop_limit_order(symbol, side, quantity, stop_loss_price, stop_loss_price)
            logger.info("Simulated OCO (Two orders created).")
            return {"take_profit_order": take_profit, "stop_loss_order": stop_loss}
        except Exception as e:
            logger.critical(f"Error simulating OCO order: {e}")
            return None
