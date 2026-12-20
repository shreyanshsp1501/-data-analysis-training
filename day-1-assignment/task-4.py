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



# Task 4: Safe File Handling

# Saving the dataset into a CSV file

df.to_csv("students.csv", index=False)

print("CSV file saved successfully.")


# Function to read a CSV file safely

def load_data(filename):
    try:
        data = pd.read_csv(filename)

        print("File loaded successfully.")

        return data

    except FileNotFoundError:
        print("Error: File not found.")

        return None


# Reading the correct file

students = load_data("students.csv")

if students is not None:
    print(students.head())


# Reading an incorrect file

student2 = load_data("wrongfile.csv")