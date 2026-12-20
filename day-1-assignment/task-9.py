import numpy as np
import pandas as pd
from scipy import stats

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
    np.round( 30 + 5 * df["Study_Hours"]+ 0.2 * df["Attendance"]+ np.random.normal(0, 6, n)),0,100).astype(int)

# Task 9: Confidence Interval

# Finding average marks

mean_marks = df["Marks"].mean()

# Finding standard error of mean

standard_error = stats.sem(df["Marks"])

# Calculating 95% confidence interval

confidence_interval = stats.t.interval(
    confidence=0.95,
    df=len(df["Marks"]) - 1,
    loc=mean_marks,
    scale=standard_error
)

print("Mean Marks:", mean_marks)

print("95% Confidence Interval:")
print(confidence_interval)