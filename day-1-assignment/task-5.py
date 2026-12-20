import numpy as np
import pandas as pd

# Creating the dataset

np.random.seed(42)

n = 40

df = pd.DataFrame({
    "Student_ID": range(1, n + 1),
    "Branch": np.random.choice(["CSE", "ECE", "ME", "CE"], n),
    "Study_Hours": np.round(np.random.uniform(1, 8, n), 1),
    "Attendance": np.random.randint(55, 100, n)
})

df["Marks"] = np.clip(
    np.round(
        30 + 5 * df["Study_Hours"]
        + 0.2 * df["Attendance"]
        + np.random.normal(0, 6, n)
    ),
    0,
    100
).astype(int)


# Task 5: Grouping with Pandas

# Finding average Marks and Study Hours for each branch

branch_summary = df.groupby("Branch")[["Marks", "Study_Hours"]].mean()

print("Average Marks and Study Hours by Branch:")
print(branch_summary)


# Finding the branch with highest average marks

highest_branch = branch_summary["Marks"].idxmax()

print(highest_branch)

# branch with highest avg marks 
highest_branch = (
    branch_summary["Marks"].idxmax()
)
print ("branch with highest avg marks:",
         highest_branch )

# Displaying top 5 students based on marks

top_students = df.sort_values(by="Marks", ascending=False).head(5)


print(top_students)