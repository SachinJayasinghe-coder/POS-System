class Salary:
    def __init__(self,basic_salary,allowance):
        self.basic_salary = basic_salary
        self.allowance = allowance

    def calculate_net_salary(self):
        self.net_salary = self.basic_salary + self.allowance
        return self.net_salary
    
    def display_salary(self):
        print("Basic Salary:",self.basic_salary)
        print("Allowance:",self.allowance)
        print("Net Salary",self.calculate_net_salary())
    
    def __str__(self):
        return(f"Basic Salary: LKR.{str(self.basic_salary)}|"
               f"Allowance: LKR.{str(self.allowance)}|"
               f"Net Salary: LKR.{str(self.calculate_net_salary())}")