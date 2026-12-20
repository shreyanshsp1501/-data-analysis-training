import numpy as np
import pandas as pd


np.random.seed(42)
n = 40

df = pd.DataFrame({
      "Student_ID": range(1, n + 1),
"Branch": np.random.choice(["CSE", "ECE", "ME", "CE"], n),
  "Study_Hours": np.round(np.random.uniform(1, 8, n), 1),
   "Attendance": np.random.randint(55, 100, n),
})

df["Marks"] = np.clip(
    np.round(
   30 + 5 * df["Study_Hours"] +
        0.2 * df["Attendance"] +
           np.random.normal(0, 6, n)),0,100
).astype(int)


# Task 1: Creating a grading function

def get_grade(marks):
    if marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "F"

# Adding Grade column
df["Grade"] = df["Marks"].apply(get_grade)

# Showing first 5 records
print(df.head())

# Counting grades
print("\nGrade Distribution:")
print(df["Grade"].value_counts())
