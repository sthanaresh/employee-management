class Employee:

    def __init__(self, employee_id, name, email, department):
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.department = department

    def display_info(self):
        print(f"Employee ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Department: {self.department}")

    def calculate_salary(self):
        raise NotImplementedError()
