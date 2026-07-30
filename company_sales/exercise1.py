import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales/company_sales_data.csv")

print(data.head())  # This prints the first 5 rows

# Extract the required columns
months = data["month_number"]
total_profit = data["total_profit"]

# Plot the graph
plt.plot(months, total_profit, marker='o', linewidth=2)

# Add title and labels
plt.title("Company Profit per Month")
plt.xlabel("Month Number")
plt.ylabel("Total Profit")

# Display grid
plt.grid(True)

# Show the graph
plt.show()
