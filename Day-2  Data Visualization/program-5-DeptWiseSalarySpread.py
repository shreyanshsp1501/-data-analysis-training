import matplotlib.pyplot as plt

# Store salary data for different departments

IT_salary = [40000, 45000, 50000, 55000, 70000]
HR_salary = [30000, 35000, 40000, 45000, 50000]
Finance_salary = [40000, 45000, 50000, 55000, 60000]
salary_data = [IT_salary, HR_salary, Finance_salary]


# Set the size of the figure.

plt.figure(figsize=(8, 5))
plt.boxplot(
    salary_data,
    tick_labels=["IT", "HR", "Finance"]
)

# Add the title

plt.title("Department-Wise Salary Spread")
plt.xlabel("Departments")
plt.ylabel("Salary (Rs.)")
plt.grid(True)

plt.show()
