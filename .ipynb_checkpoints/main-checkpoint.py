import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Display first 5 rows
print(df.head())

# Total revenue
total_revenue = df["Total_Sales"].sum()
print("\nTotal Revenue:", total_revenue)

# Product-wise sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nProduct Wise Sales:")
print(product_sales)

# Bar Chart
product_sales.plot(kind="bar")

plt.title("Product Wise Sales")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("visualizations/product_sales.png")

plt.show()