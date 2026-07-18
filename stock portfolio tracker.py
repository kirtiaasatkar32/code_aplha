# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150,
    "AMZN": 170,
    "MSFT": 320
}

total = 0

print("=" * 40)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 40)
print("Available Stocks")
print("-----------------------------")

for stock in stocks:
    print(stock, "- $", stocks[stock])

print()

n = int(input("How many different stocks do you have? "))

result = ""

for i in range(n):
    print("\nStock", i + 1)

    name = input("Enter Stock Name: ").upper()

    if name in stocks:
        quantity = int(input("Enter Quantity: "))

        price = stocks[name]
        investment = price * quantity
        total = total + investment

        print("Investment =", investment)

        result = result + name + "  Quantity: " + str(quantity) + "  Investment: $" + str(investment) + "\n"

    else:
        print("Stock Not Available!")

print("\n==============================")
print("Total Investment = $", total)
print("==============================")

# Save report in a text file
file = open("portfolio.txt", "w")
file.write("STOCK PORTFOLIO REPORT\n")
file.write("-------------------------\n")
file.write(result)
file.write("\nTotal Investment = $" + str(total))
file.close()

print("\nPortfolio saved successfully in 'portfolio.txt'")