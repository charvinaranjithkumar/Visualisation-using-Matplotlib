import pandas as pd
import matplotlib.pyplot as plt
import calendar
file = pd.read_csv("Company sales Data.csv") 
months_numbers =  file['month_number']
months = [calendar.month_abbr[m] for m in months_numbers]
profit_column = file['total_profit'] 
def company_profit():
    plt.plot(months, profit_column, marker="v",mfc="r", ms=6, linestyle='dashdot', color="black", linewidth=1)
    plt.title("Visualising Company's Profit!", fontsize=16)
    plt.xlabel("Months", fontsize=12)
    plt.ylabel("Profits", fontsize=12)
    plt.show()

company_profit()
