from employee import Employee
from salary import Salary
from attendance import Attendance
from leave import Leave

def display_menu():
    while True:
        print("\n****************************************")
        print("******************WELCOME*****************")
        print("1.Create Employee")
        print("2.Create Salary")
        print("3.Attendance")
        print("4.Leaves")
        print("5.Exit")
        print("\n****************************************")

        option = input("Enter Option:[1,2,3,4,5]:")
        if option.isdigit():
            option = int(option)
            if option in [1,2,3,4]:
                return option
        else:
            print("Enter valid option")

def create_employee():
    emp_id = input("Enter Employee id:")
    name = input("Enter employee name:")
    department = input("Enter department:")
    designation = input("Enter designation:")

    emp = Employee(emp_id,name,department,designation)
    print("Employee created Succesfully")
    emp.display_employee()
    print(emp)

def create_salary():
    basic_salary = input("Enter Basic Salary:")
    if basic_salary.replace(".","").isdigit():
        basic_salary = float(basic_salary)

    allowance = input("Enter allowance:")
    if allowance.replace(".","").isdigit():
        allowance = float(allowance)

    sal = Salary(basic_salary,allowance)
    sal.display_salary()
    print(sal)

def create_attendance():
    standard_days = input("Enter Standard days:")
    if standard_days.isdigit():
        standard_days = int(standard_days)

    working_days = input("Enter worked days:")
    if working_days.isdigit():
        working_days = int(working_days)

    att = Attendance(standard_days,working_days)
    att.display_attendance()
    print(att)

def create_leave():
    standard_leaves = input("Enter standard leaves:")
    if standard_leaves.isdigit():
        standard_leaves = int(standard_leaves)

    actual_leaves = input("Enter actual leaves:")
    if actual_leaves.isdigit():
        actual_leaves = int(actual_leaves)
    
    sick_leaves = input("Enter sick leaves:")
    if sick_leaves.isdigit():
        sick_leaves = int(sick_leaves)
    
    casual_leaves = input("Casual leaves:")
    if casual_leaves.isdigit():
        casual_leaves = int(casual_leaves)

    leaves = Leave(standard_leaves,actual_leaves,sick_leaves,casual_leaves)
    leaves.display_leaves()
    print(leaves)

def main():
    while True:
        option = display_menu()
        if option == 1:
            create_employee()
        if option == 2:
            create_salary()
        if option == 3:
            create_attendance()
        if option == 4:
            create_leave()
        if option == 4:
            print("Thank You")
            break
        
if __name__ == "__main__":
    main()