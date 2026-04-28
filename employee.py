from enum import Enum

class Status(Enum):
    Active = 1
    Inactive = 2

class Employee:
    def __init__(self,emp_id,name,department,designation):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.designation = designation
        self.status = Status.Active

    def display_employee(self):
        print("Employee Id:",self.emp_id)
        print("Name:",self.name)
        print("Department:",self.department)
        print("Designation:",self.designation)
        print("Status:",self.status.name)

    def __str__(self):
        return(f"Employee Id:{str(self.emp_id)}|"
               f"Name:{str(self.name)}|"
               f"Department:{str(self.department)}|"
               f"Designation:{str(self.designation)}|"
               f"Status:{str(self.status.name)}")
