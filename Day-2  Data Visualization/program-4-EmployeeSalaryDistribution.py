# Write a Python program using Matplotlib to create a histogram showing
#  the distribution of employee salaries. Set the figure size to 8×5,
#  divide the data into 5 bins, and add a title and labels for both axes.

import matplotlib.pyplot as plt

# Store employee salary data
salaries = [25000, 30000, 35000, 38000, 40000, 42000,
            48000, 50000, 52000, 55000, 60000, 65000, 70000]

# Set the size of the figure..
plt.figure(figsize=(8, 5))

# Create a histogram

plt.hist(
    salaries,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
# Add title and frames
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (Rs.)")
plt.ylabel("No. of Employees")

plt.show()
