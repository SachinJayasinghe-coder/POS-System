class Leave:
    def __init__(self,standard_leaves,actual_leaves,sick_leaves,casual_leaves):
        self.standard_leaves = standard_leaves
        self.actual_leaves = actual_leaves
        self.sick_leaves = sick_leaves
        self.casual_leaves = casual_leaves

    def calculate_unpaid_leaves(self):
        self.unpaid_leaves = self.standard_leaves - self.casual_leaves
        if self.unpaid_leaves > 0:
            return self.unpaid_leaves
    
    def display_leaves(self):
        print("Leaves:",self.actual_leaves)
        print("Sick Leaves:",self.sick_leaves)
        print("Casual leaves:",self.casual_leaves)
        print("unpaid_leaves:",self.calculate_unpaid_leaves())

    def __str__(self):
        return (f"Leaves:{str(self.actual_leaves)}|"
                f"Sick Leaves:{str(self.sick_leaves)}|"
                f"Casual leaves:{str(self.casual_leaves)}|"
                f"Unpaid leaves:{str(self.calculate_unpaid_leaves())}")