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
    np.round(30 + 5 * df["Study_Hours"]+ 0.2 * df["Attendance"]+ np.random.normal(0, 6, n)),0,100).astype(int)

# Task 6: Fast Calculations with NumPy

# Converting Marks column to NumPy array

marks_array = df["Marks"].to_numpy()

# Finding mean and standard deviation
mean_marks = marks_array.mean()
std_marks = marks_array.std()

# Calculating z-score

z_scores = (marks_array - mean_marks) / std_marks
print("Z-Scores:")
print(z_scores)

# Counting students with z-score greater than 1

count = np.sum(z_scores > 1)
print("\nNumber of students with z-score greater than 1:")
print(count)