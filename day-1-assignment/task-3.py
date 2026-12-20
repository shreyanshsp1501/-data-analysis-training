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

# Task 3: Creating a function to find basic summary of values

def summary(*values, round_to=2):

    # Storing all results in a dictionary
    result = {
        "count": len(values),
        "minimum": min(values),
        "maximum": max(values),
        "average": round(sum(values) / len(values), round_to)
    }

    return result


# Testing the function with sample values

print("Summary of sample values:")
print(summary(10, 20, 30))


# Testing the function with Marks column

print("\nSummary of student marks:")
print(summary(*df["Marks"]))