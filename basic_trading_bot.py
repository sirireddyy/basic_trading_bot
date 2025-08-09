import time
import random
import threading

# Initial balances
usd_balance = 10000.0
btc_balance = 0.0
btc_price = 50000.0
running = True

def price_updater():
    global btc_price, running
    while running:
        change = random.uniform(-200, 200)  # price changes by ±$200
        btc_price = max(1000, btc_price + change)  # Prevent going below $1k
        time.sleep(3)

def display_status():
    print("\n📈 Current BTC Price: ${:,.2f}".format(btc_price))
    print("💰 USD Balance: ${:,.2f} | ₿ BTC Balance: {:.6f}".format(usd_balance, btc_balance))

def trading_bot():
    global usd_balance, btc_balance, running
    print("🚀 Offline Trading Bot Started")
    print("Starting balance: $", usd_balance)
    print("Type 'buy <amount>' or 'sell <amount>' (amount in BTC), or 'quit' to exit.")

    while running:
        display_status()
        action = input("\nYour action: ").strip().lower()

        if action == "quit":
            running = False
            break

        try:
            cmd, amount = action.split()
            amount = float(amount)

            if cmd == "buy":
                cost = amount * btc_price
                if usd_balance >= cost:
                    usd_balance -= cost
                    btc_balance += amount
                    print(f"✅ Bought {amount} BTC for ${cost:,.2f}")
                else:
                    print("❌ Not enough USD to buy.")

            elif cmd == "sell":
                if btc_balance >= amount:
                    revenue = amount * btc_price
                    btc_balance -= amount
                    usd_balance += revenue
                    print(f"✅ Sold {amount} BTC for ${revenue:,.2f}")
                else:
                    print("❌ Not enough BTC to sell.")

            else:
                print("❌ Invalid command.")

        except ValueError:
            print("❌ Invalid input. Example: buy 0.1 or sell 0.05")

if __name__ == "__main__":
    # Start price update thread
    threading.Thread(target=price_updater, daemon=True).start()
    trading_bot()
    print("\n👋 Bot stopped. Final Balances:")
    display_status()
import time
import random
import threading

# Initial balances
usd_balance = 10000.0
btc_balance = 0.0
btc_price = 50000.0
running = True

def price_updater():
    global btc_price, running
    while running:
        change = random.uniform(-200, 200)  # price changes by ±$200
        btc_price = max(1000, btc_price + change)  # Prevent going below $1k
        time.sleep(3)

def display_status():
    print("\n📈 Current BTC Price: ${:,.2f}".format(btc_price))
    print("💰 USD Balance: ${:,.2f} | ₿ BTC Balance: {:.6f}".format(usd_balance, btc_balance))

def trading_bot():
    global usd_balance, btc_balance, running
    print("🚀 Offline Trading Bot Started")
    print("Starting balance: $", usd_balance)
    print("Type 'buy <amount>' or 'sell <amount>' (amount in BTC), or 'quit' to exit.")

    while running:
        display_status()
        action = input("\nYour action: ").strip().lower()

        if action == "quit":
            running = False
            break

        try:
            cmd, amount = action.split()
            amount = float(amount)

            if cmd == "buy":
                cost = amount * btc_price
                if usd_balance >= cost:
                    usd_balance -= cost
                    btc_balance += amount
                    print(f"✅ Bought {amount} BTC for ${cost:,.2f}")
                else:
                    print("❌ Not enough USD to buy.")

            elif cmd == "sell":
                if btc_balance >= amount:
                    revenue = amount * btc_price
                    btc_balance -= amount
                    usd_balance += revenue
                    print(f"✅ Sold {amount} BTC for ${revenue:,.2f}")
                else:
                    print("❌ Not enough BTC to sell.")

            else:
                print("❌ Invalid command.")

        except ValueError:
            print("❌ Invalid input. Example: buy 0.1 or sell 0.05")

if __name__ == "__main__":
    # Start price update thread
    threading.Thread(target=price_updater, daemon=True).start()
    trading_bot()
    print("\n👋 Bot stopped. Final Balances:")
    display_status()