import sys

class investment():

    def __init__(self,ticker ,shares,purchase_price,current_price ):
        self.ticker=ticker
        self.shares=shares
        self.purchase_price=purchase_price
        self.current_price=current_price
    def amount_invested(self):
        return (self.shares*self.purchase_price)
    def current_value(self):
        return (self.shares*self.current_price)
    def profit_loss(self):
        cv=self.current_value()
        ai=self.amount_invested()
        return cv-ai
    def return_percentage(self):
        cv=self.current_value()
        ai=self.amount_invested()
        if ai==0:
            return 0
        return ((cv-ai)/ai)*100
    



class Portfolio():
    def __init__(self):
        self.investments=[]
    def add_investment(self,investment):
        self.investments.append(investment)
    def remove_investment(self,ticker):
        for inv in self.investments:
            if inv.ticker==ticker:
                self.investments.remove(inv)
                return True
        return False
         
    def total_invested(self):
        total=0
        for investment in self.investments:
            total+=investment.amount_invested()
        return total
    def total_current_value(self):
        tcv=0
        for i in self.investments:
            tcv+=i.current_value()
        return tcv
    def total_profit_loss(self):
        ti=self.total_invested()
        tcv=self.total_current_value()
        return tcv-ti

    def total_return_percentage(self):
        ti=self.total_invested()
        tcv=self.total_current_value()
        if ti==0:
            return 0 
        return  ((tcv-ti)/ti)*100

    def best_investment(self):
        if not self.investments:
            return None
        best = self.investments[0]

        for inv in self.investments:
            if inv.return_percentage()>best.return_percentage():
                best=inv
        return best
    def worst_investment(self):
        if not self.investments:
            return None
        worst=self.investments[0]

        for inv in self.investments:
            if inv.return_percentage()<worst.return_percentage():
                worst=inv
        return worst


def main():
    portfolio = Portfolio()
    while True: 
        choice = input("""
 ~   INVESTMENT PORTFOLIO TRACKER   ~

1. Add investment
2. View investments
3. Portfolio summary
4. Best investment
5. Worst investment
6. Remove investment
7. Exit

Choose:""")
 


        if choice=="1":
            ticker=input("Enter ticker symbol:").strip().upper()
            try:
                shares=float(input("Enter number of shares:"))
                p_price=float(input("Enter purchase price:"))
                c_price=float(input("enter current price:"))

                inv=investment(ticker,shares,p_price,c_price)
                portfolio.add_investment(inv)
                print(f"Added {ticker} to portfolio")
            except ValueError:
                print(f"Invalid Input. Please enter numbers for shares and prices")
        elif choice=="2":
            if not  portfolio.investments:
                print( "No investments yet")
            else:
                for inv in portfolio.investments:
                    print(f"""
                    {inv.ticker}
                    Shares : {inv.shares}
                    Value: {inv.current_value():.2f}
                    Return : {inv.return_percentage():.2f}%""")

        elif choice == "3":
            print(f"""
            Total Invested: ${portfolio.total_invested():.2f}
            Current Value:  ${portfolio.total_current_value():.2f}
            Profit/Loss:    ${portfolio.total_profit_loss():.2f}
            Total Return:   {portfolio.total_return_percentage():.2f}%""")

        elif choice == "4":
            best = portfolio.best_investment()
            if best:
                print(f"Best Performer: {best.ticker} ({best.return_percentage():.2f}%)")
            else:
                print("No investments found.")

        elif choice == "5":
            worst = portfolio.worst_investment()
            if worst:
                print(f"Worst Performer: {worst.ticker} ({worst.return_percentage():.2f}%)")
            else:
                print("No investments found.")

        elif choice == "6":
            ticker = input("Enter ticker to remove: ").strip().upper()
            if portfolio.remove_investment(ticker):
                print(f"Removed {ticker.upper()}.")
            else:
                print("Ticker not found.")

        elif choice == "7":
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()






