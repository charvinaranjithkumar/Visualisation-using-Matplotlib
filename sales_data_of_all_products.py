import pandas as pd
import matplotlib.pyplot as plt
import calendar
file = pd.read_csv("Company sales Data.csv")
months_numbers = file['month_number']
months = [calendar.month_abbr[m] for m in months_numbers]
cols = file.columns
items = cols[1:7]
products = file[items]
plt.plot(months, products.iloc[:,0], marker="v", mfc="r", ms=6, linestyle='dashdot', color="black", linewidth=1, label=items[0])
plt.plot(months, products.iloc[:,1], marker="v", mfc="r", ms=6, linestyle='dashdot', color="b", linewidth=1, label=items[1])
plt.plot(months, products.iloc[:,2], marker="v", mfc="r", ms=6, linestyle='dashdot', color="y", linewidth=1, label=items[2])
plt.plot(months, products.iloc[:,3], marker="v", mfc="r", ms=6, linestyle='dashdot', color="olive", linewidth=1, label=items[3])
plt.plot(months, products.iloc[:,4], marker="v", mfc="r", ms=6, linestyle='dashdot', color="m", linewidth=1, label=items[4])
plt.plot(months, products.iloc[:,5], marker="v", mfc="r", ms=6, linestyle='dashdot', color="brown", linewidth=1, label=items[5])
plt.title("Sales Comparison of All Products")
plt.xlabel("Months")
plt.ylabel("Sales (Units)")
plt.legend()
plt.show()


