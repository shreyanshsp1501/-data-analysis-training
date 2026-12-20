print("===== COUNTING =====")

for i in range(1, 11):
    print(i)

print("===== LOOP ENDED =====")
 
#  next example
print("===== EMPLOYEE DATABASE =====")

employees = {
    101: "Saurabh",
    102: "Himesh",
    103: "Himani",
    104: "John",
    105: "Ankit"
}

employee_no = int(input("Enter Employee Number: "))

if employee_no in employees:
    print("Employee Name:", employees[employee_no])
else:
    print("Employee not found.")

print("===== END =====")...
