import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
data = pd.read_csv("company_sales/company_sales_data.csv")

# Extract the required columns
months = data["month_number"]
bathing_soap = data["bathingsoap"]
facewash = data["facewash"]

# Create the figure
plt.figure(figsize=(8, 6))

# First subplot
plt.subplot(2, 1, 1)
plt.plot(months, bathing_soap, marker='o')
plt.title("Bathing Soap Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

# Second subplot
plt.subplot(2, 1, 2)
plt.plot(months, facewash, marker='o')
plt.title("Facewash Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

# Adjust layout
plt.tight_layout()

# Display the plots
plt.show()