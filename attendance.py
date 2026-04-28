class Attendance:
    def __init__(self,standard_days,working_days):
        self.standard_days = standard_days
        self.working_days = working_days

    def calculate_working_time(self):
        self.working_time = self.working_days*8
        return self.working_time
    
    def calculate_over_time(self):
        self.standard_time = self.standard_days*8
        self.over_time = self.working_time - self.standard_time
        if self.over_time > 0:
            return self.over_time
    
    def calculate_absence(self):
        self.absence = self.standard_days - self.working_days
        return self.absence
    
    def display_attendance(self):
        print("Working days:",self.working_days)
        print("Working hours:",self.calculate_working_time())
        print("Over Time:",self.calculate_over_time())
        print("Absence:",self.calculate_absence())

    def __str__(self):
        return (f"Working Days:{str(self.working_days)}|"
                f"Working Time:{str(self.calculate_working_time())}|"
                f"Over Time:{str(self.calculate_over_time())}|"
                f"Absence:{str(self.calculate_absence())}")