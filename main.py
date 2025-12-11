# main.py

from data import STOCK_PRICES
from portfolio import calculate_investment, save_to_file
from utils import is_valid_stock, is_valid_quantity

def main():
    print("📈 Welcome to the Stock Portfolio Tracker!")
    print("Available stocks:")
    for stock, price in STOCK_PRICES.items():
        print(f"→ {stock}: ${price}")
    print("\nType 'done' when finished.\n")

    portfolio = {}
    total_value = 0

    while True:
        stock = input("Enter stock symbol: ").strip()
        if stock.lower() == "done":
            break

        if not is_valid_stock(stock, STOCK_PRICES):
            print("❌ Invalid stock! Try again.\n")
            continue

        quantity = input("Enter quantity: ").strip()
        if not is_valid_quantity(quantity):
            print("❌ Invalid quantity! Must be a positive number.\n")
            continue

        quantity = int(quantity)
        portfolio[stock.upper()] = portfolio.get(stock.upper(), 0) + quantity

        value = calculate_investment(stock, quantity)
        total_value += value

        print(f"✔️ Added {quantity} shares of {stock.upper()}.\n")

    print("\n============ FINAL PORTFOLIO ============")
    for stock, qty in portfolio.items():
        print(f"{stock}: {qty} shares (Price: ${STOCK_PRICES[stock]})")

    print(f"\n💰 Total Investment Value = ${total_value}")

    save = input("\nSave report to file? (y/n): ").lower()
    if save == "y":
        save_to_file(portfolio, total_value)
        print("📄 Report saved to portfolio_report.txt")

    print("\nThank you for using the Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()
