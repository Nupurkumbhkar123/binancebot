# src/bot.py

import argparse
from src.orders import BinanceOrderManager
from src.advanced_orders import AdvancedOrderManager
from src.utils import logger, setup_logging 
import sys

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot for Testnet.",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument('command', type=str,
                        choices=['market', 'limit', 'stop-limit', 'take-profit-limit', 'oco-simulate', 'balance', 'open-orders', 'cancel'],
                        help="""
    market       : Place a market order.
    limit        : Place a limit order.
    stop-limit   : Place a stop-limit order (triggers a limit order).
    take-profit-limit: Place a take-profit-limit order (triggers a limit order).
    oco-simulate : Simulate an OCO (One-Cancels-the-Other) order (places two separate orders).
    balance      : Get account balance.
    open-orders  : List open orders.
    cancel       : Cancel a specific order by ID or Client Order ID.
                        """)
    parser.add_argument('--symbol', type=str, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument('--side', type=str, choices=['BUY', 'SELL'], help="Order side (BUY or SELL)")
    parser.add_argument('--quantity', type=float, help="Order quantity")
    parser.add_argument('--price', type=float, help="Price for limit or stop-limit orders")
    parser.add_argument('--stop-price', type=float, help="Stop price for stop-limit or take-profit-limit orders")
    parser.add_argument('--time-in-force', type=str, default='GTC', choices=['GTC', 'IOC', 'FOK'],
                        help="Time in Force for limit/stop-limit orders (GTC, IOC, FOK)")
    parser.add_argument('--order-id', type=int, help="Order ID to cancel")
    parser.add_argument('--client-order-id', type=str, help="Client Order ID to cancel")
    parser.add_argument('--asset', type=str, default='USDT', help="Asset to check balance for (default: USDT)")

    args = parser.parse_args()

    
    order_manager = BinanceOrderManager()
    advanced_manager = AdvancedOrderManager() 

    print(f"\n--- Executing Command: {args.command.upper()} ---")

    if args.command == 'market':
        if not all([args.symbol, args.side, args.quantity]):
            parser.error("For market orders, --symbol, --side, and --quantity are required.")
        response = order_manager.place_market_order(args.symbol.upper(), args.side, args.quantity)
        if response:
            print(f"Market order placed: {response}")
    
    elif args.command == 'limit':
        if not all([args.symbol, args.side, args.quantity, args.price]):
            parser.error("For limit orders, --symbol, --side, --quantity, and --price are required.")
        response = order_manager.place_limit_order(args.symbol.upper(), args.side, args.quantity, args.price, args.time_in_force)
        if response:
            print(f"Limit order placed: {response}")

    elif args.command == 'stop-limit':
        if not all([args.symbol, args.side, args.quantity, args.stop_price]):
            parser.error("For stop-limit orders, --symbol, --side, --quantity, and --stop-price are required.")
        
        response = advanced_manager.place_stop_limit_order(
            args.symbol.upper(), args.side, args.quantity, args.price, args.stop_price, args.time_in_force
        )
        if response:
            print(f"Stop-Limit/Market order placed: {response}")

    elif args.command == 'take-profit-limit':
        if not all([args.symbol, args.side, args.quantity, args.price, args.stop_price]):
            parser.error("For take-profit-limit orders, --symbol, --side, --quantity, --price, and --stop-price are required.")
        response = advanced_manager.place_take_profit_limit_order(
            args.symbol.upper(), args.side, args.quantity, args.price, args.stop_price, args.time_in_force
        )
        if response:
            print(f"Take-Profit-Limit order placed: {response}")

    elif args.command == 'oco-simulate':
        if not all([args.symbol, args.side, args.quantity, args.price, args.stop_price]):
            parser.error("For OCO simulation, --symbol, --side, --quantity, --price (as take-profit), and --stop-price (as stop-loss) are required.")
        
        response = advanced_manager.simulate_oco_order(
            args.symbol.upper(), args.side, args.quantity, args.price, args.stop_price
        )
        if response:
            print("OCO simulation orders details:")
            for order_type, details in response.items():
                print(f"  {order_type.replace('_', ' ').title()}: Order ID: {details.get('orderId')}, Client Order ID: {details.get('clientOrderId')}")
    
    elif args.command == 'balance':
        balance = order_manager.get_account_balance(args.asset.upper())
        if balance is not None:
            print(f"Current {args.asset.upper()} Balance: {balance}")
        else:
            print(f"Could not retrieve {args.asset.upper()} balance.")

    elif args.command == 'open-orders':
        open_orders = order_manager.get_open_orders(args.symbol.upper() if args.symbol else None)
        if open_orders:
            print(f"--- Open Orders ({len(open_orders)}) ---")
            for order in open_orders:
                print(f"  Order ID: {order['orderId']}, Client ID: {order['clientOrderId']}, Symbol: {order['symbol']}, "
                      f"Side: {order['side']}, Type: {order['type']}, Status: {order['status']}, "
                      f"Orig Qty: {order['origQty']}, Executed Qty: {order['executedQty']}, Price: {order['price']}")
        else:
            print("No open orders found.")

    elif args.command == 'cancel':
        if not args.symbol:
            parser.error("For cancelling orders, --symbol is required.")
        if not args.order_id and not args.client_order_id:
            parser.error("For cancelling orders, either --order-id or --client-order-id is required.")
        response = order_manager.cancel_order(args.symbol.upper(), args.order_id, args.client_order_id)
        if response:
            print(f"Order cancellation initiated: {response}")
    
    print("\n--- Command Execution Finished ---")
    logger.info(f"Command '{args.command}' execution finished.")

if __name__ == "__main__":
    main()