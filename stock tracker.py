stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}
portfolio = {}
total_investment = 0
print("=" * 27)
print("  STOCK PORTFOLIO TRACKER")
print("=" * 27)
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")
while True:
    stock_name = input("\nEnter stock name: ").upper()
    if stock_name not in stock_prices:
        print("Invalid stock name! Try again.")
        continue
    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue
    except ValueError:
        print("Please enter a valid number!")
        continue
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    choice = input("Do you want to add another stock? (yes/no): ").lower()
    if choice != "yes":
        break
print("\n" + "=" * 30)
print("       PORTFOLIO SUMMARY")
print("=" * 30)
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment
    print(f"{stock} | Quantity: {quantity} | "
          f"Price: ${price} | Total: ${investment}")
print("-" * 40)
print(f"TOTAL INVESTMENT: ${total_investment}")
print("=" * 40)
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${investment}\n")
    file.write(f"\nTotal Investment: ${total_investment}")
print("\nPortfolio saved successfully!")
