# test_advanced_orders.py
from src.advanced_orders import AdvancedOrderManager

if __name__ == "__main__":
    manager = AdvancedOrderManager()

    symbol = "BTCUSDT"
    side = "BUY"
    quantity = 0.001
    stop_price = 64000
    limit_price = 63950

    # Test Stop-Limit
    print("Testing Stop-Limit Order:")
    manager.place_stop_limit_order(symbol, side, quantity, limit_price, stop_price)

    # Test Take-Profit
    print("Testing Take-Profit Order:")
    manager.place_take_profit_limit_order(symbol, "SELL", quantity, 66000, 66010)

    # Test OCO Simulation
    print("Testing Simulated OCO:")
    result = manager.simulate_oco_order(symbol, "SELL", quantity, 66000, 63500)
    print(result)
