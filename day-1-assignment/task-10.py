import numpy as np
import pandas as pd
from scipy import stats

# Creating the dataset..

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


# Task 10: One Sample t-Test...

# Performing t-test..

t_statistic, p_value = stats.ttest_1samp(df["Marks"], 60)

print("t_statistic:", t_statistic)
print("p_value:", p_value)


# Decision based on 0.05 significance level

if p_value < 0.05:
    print("Reject H0")
else:
    print("Fail to Reject H0")
