employees = [ [101, "Saurabh"],[102, "Himesh"],[103, "Himani"], [104, "John"],[105, "Ankit"]]
num = int(input("Enter employee number: "))
for employee in employees:
    
    if employee[0] == num:
        print("Employee exists")
        print("Name:", employee[1])
        break
else:
    print("Employee does not exist").
