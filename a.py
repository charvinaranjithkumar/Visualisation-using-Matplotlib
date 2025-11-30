import pandas as pd
import matplotlib.pyplot as plt

file = pd.read_csv("Company sales Data.csv")

months = file['month_number']

products = file[['facecream','facewash','toothpaste',
                 'bathingsoap','shampoo','moisturizer']]

for col in products.columns:
    plt.plot(months, products[col], marker='o', label=col)

plt.title("Sales Comparison of All Products")
plt.xlabel("Month Number")
plt.ylabel("Sales (Units)")
plt.legend()
plt.grid(True)
plt.show()
