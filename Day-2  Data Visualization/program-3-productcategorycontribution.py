import matplotlib.pyplot as plt

# Product categories
categories = ["Electronics", "Clothing", "Grocery", "Furniture", "Sports"]

sales = [45000, 30000, 20000, 15000, 10000]

plt.figure(figsize=(7, 7))

plt.pie(
    sales,
    labels=categories,
    autopct="%1.1f%%"
)

plt.title("Sales by Product Category")

plt.show()
