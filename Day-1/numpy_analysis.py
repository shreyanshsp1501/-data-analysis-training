import pandas as pd
import numpy as np

salary_series = pd.Series([65000, 58000, 45000, 59000, 25000, 16000])

print("================== salary_series ==================")

print(salary_series)
print("====================Defining Properties====================")

print(salary_series.index)
print(salary_series.values)
print(salary_series.dtype)
employee_data = {
    "Employee_ID": ["E101","E102","E103","E104","E105","E106","E107","E108"],
    "Employee_Name": ["Amit Sharma","Neha Verma","Rahul Singh","Priya Sharma",
                      "Mohit Jain","Sneha Kapoor","Arjun Gupta","Pooja Yadav"],
    "Department": ["Sales","HR","Sales","Finance","IT","Sales","IT","Finance"],
    "City": ["Delhi","Mumbai","Pune","Delhi","Mumbai","Bengaluru","Pune","Delhi"],
    "Salary": [65000,58000,72000,80000,85000,68000,90000,76000],
    "Experience": [5,4,7,8,5,6,4,6],
    "Rating": [4.5,4.2,4.8,4.6,4.1,4.7,4.9,4.3]
}

print("==========Create Employee DataFrame==========")
employees_df = pd.DataFrame(employee_data)
print(employees_df).
