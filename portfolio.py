# portfolio.py

from data import STOCK_PRICES

def calculate_investment(stock_name, quantity):
    """Returns total investment for one stock."""
    price = STOCK_PRICES.get(stock_name.upper())
    if price is None:
        return None  # stock not found
    return price * quantity

def save_to_file(portfolio, total_value, filename="portfolio_report.txt"):
    """Saves the portfolio summary to a text file."""
    with open(filename, "w") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("=======================\n\n")
        for stock, qty in portfolio.items():
            price = STOCK_PRICES[stock]
            f.write(f"{stock} - Qty: {qty} | Price: ${price}\n")
        f.write(f"\nTotal Investment Value = ${total_value}\n")
