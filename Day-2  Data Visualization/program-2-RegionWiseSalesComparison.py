import matplotlib.pyplot as plt

# region wise sales data 
regions = ["North", "South", "East", "West","Central"]
sales = [50000, 60000, 55000, 70000, 65000]
 
#   create bar chart ..
plt.bar (regions, sales, color="skyblue")

# add titles and labels

plt.title("Region-wise sales comparison")
plt.xlabel(" Regions")
plt.ylabel("Sales (Rs.)")

# show chart ..
plt.show()
