stock_tracker={"AAPL": 180,"TSLA":250}
portfolio={}
total_investments=[]
while(True):
    stock_name = input("Enter stock name: ").strip().upper()
    if stock_name not in stock_tracker:
        print("Invalid stock name! Please enter a valid name.")
        continue
    try:
        quantity = int(input("Enter your stock quantity: "))
    except ValueError:
        print("Invalid quantity! Please enter a number.")
        continue
    if stock_name in stock_tracker:
        stock_price = stock_tracker[stock_name]
    else:
        print("Stock not available!")
        continue
    total_investment=stock_tracker[stock_name]*quantity
    stock_investment = stock_price * quantity
    if stock_name in portfolio:
        portfolio[stock_name] += stock_investment
    else:
        portfolio[stock_name] = stock_investment
    print("Investment in", stock_name, "is:", stock_investment)
    total_investments.append(total_investment)
    choice = input("Do you want to enter another stock? (yes/no): ").lower()
    if(choice=="no"):
        break
 
    elif choice == "yes":
        continue
    else:
        print("Invalid choice! Please enter yes or no.")
print("\nIndividual stock investments:")

for stock in portfolio:
    print(stock, ":", portfolio[stock])

print("Total investment:", sum(total_investments))
file = open("portfolio.txt", "w")
for stock in portfolio:
    file.write(f"{stock}: {portfolio[stock]}\n")

file.write(f"Total investment: {sum(total_investments)}")
file.close()