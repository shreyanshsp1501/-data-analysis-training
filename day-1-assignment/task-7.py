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
    np.round(30 + 5 * df["Study_Hours"]+ 0.2 * df["Attendance"]+ np.random.normal(0, 6, n) ),0,100).astype(int)
# Task 7: Describing the Marks

# Finding basic statistics

mean_marks = df["Marks"].mean()
median_marks = df["Marks"].median()
mode_marks = df["Marks"].mode()[0]
variance_marks = df["Marks"].var()
std_marks = df["Marks"].std()
min_marks = df["Marks"].min()
max_marks = df["Marks"].max()

# Displaying all statistics

print("Mean:", mean_marks)
print("Median:", median_marks)
print("Mode:", mode_marks)
print("Variance:", variance_marks)
print("Standard Deviation:", std_marks)
print("Minimum Marks:", min_marks)
print("Maximum Marks:", max_marks)

# Finding quartiles

Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)
print("\nQ1:", Q1)
print("Q3:", Q3)

# Calculating IQR

IQR = Q3 - Q1
print("IQR:", IQR)

# Finding lower and upper limits

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

# Finding outliers

outliers = df[
    (df["Marks"] < lower_limit) |
    (df["Marks"] > upper_limit)
]
print("\nOutliers:")
print(outliers)