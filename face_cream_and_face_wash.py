import matplotlib.pyplot as plt
import pandas as pd
import calendar
file=pd.read_csv("Company Sales Data.csv")
months=file["month_number"]
x=[calendar.month_abbr[m] for m in months]
facewash=file["facewash"]
facecream=file["facecream"]
plt.plot(x,facecream,marker="v",ms=5,mfc="r",linestyle="dashed",color="black",linewidth=1,label="FACECREAM")
plt.plot(x,facewash,marker="v",ms=5,mfc="black",linestyle="solid",color="r",linewidth=1,label="FACEWASH")
plt.title("Facecream and Facewash Comparison")
plt.xlabel("Months")
plt.ylabel("Sales (in units)")
plt.legend()
plt.show()