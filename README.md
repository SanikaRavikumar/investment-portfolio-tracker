It's a simple python program that lets the users track their stock investments , calculate their returns , and take a look at the overview of the performance of the portfolio

I built this because I wanted to practice Object Oriented Programming while creating something useful :)

#FEATURES ADD INVESTMENTS: Users can add ticker symbols(four lettered alphabet code to represt the stock , doesnt have to four letters ) , number of shares , purchase price and its current market price

VIEW PORTFOLIO : It gives us information about the individual stock like its total value and its return percentages

PORTFOLIO SUMMARY:It gives us the total money invested , its overall current value , total profit/loss and its return rate

REMOVE STOCKS: it helps us remove the stock from our investment

INPUT VALIDATION: It make sures the input for shares , purchase price and current price are numeric valuse to ensure no exceptions occurs and prevents for crashing

#FILES

project.py: this file contains the main project which includes objects like investments and the portfolio of investments

test_project.py: contains functions that test the functions present in the main project file so as to not break the logic of the program while making changes to the main file

README.md: this is to explain what the project is and how it works

#DESIGN As mentioned earlier , i wrote this program keeping in mind about OOP , hence this project contains two classes : 1-investment and 2-portfolio

INVESTMENT: It is a blueprint for each stock entered by the user. It takes ticker , shares , purcahse price and current price as its attributes and uses basic math to calculate amount invested and return percentage

PORTFOLIO: It stores a list of investments and represents the blueprint of a real-life portfolio. It also helps in giving us information about the best/worst performer of the stock , calculating the total portfolio value and also gives us total portfolio value along with the ability to remove a stock that we no longer wish to hold

For the user interface its just a while True loop that prints a menu which has choices

I had a lot of fun coding this project despite the bugs that kept popping up. THANK YOU!# investment-portfolio-tracker
