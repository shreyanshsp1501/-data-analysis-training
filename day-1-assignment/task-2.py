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
        30 + 5 * df["Study_Hours"]
        + 0.2 * df["Attendance"]
        + np.random.normal(0, 6, n)
    ),
    0,
    100
).astype(int)

# Task 2: Using list comprehension, filter() and lambda expressions


# (a) Getting marks of students whose attendance is below 75

low_attendance_marks = [
    mark
    for mark, attendance in zip(df["Marks"], df["Attendance"])
    if attendance < 75
]

print(low_attendance_marks)



# (b) Getting all marks greater than 70 using filter() and lambda

high_marks = list(filter(lambda mark: mark > 70, df["Marks"]))

print("\nMarks above 70:")
print(high_marks)


# (c) Adding 5 grace marks to every student
# Marks should not go above 100

grace_marks = list(map(lambda mark: min(mark + 5, 100), df["Marks"]))

print("\nMarks after adding grace marks:")
print(grace_marks)
