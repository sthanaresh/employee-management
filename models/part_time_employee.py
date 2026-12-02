from models.employee import Employee

class PartTimeEmployee(Employee):

    def __init__(self, employee_id, name, email, department, hourly_rate, monthly_working_hours):
        super().__init__(employee_id, name, email, department)
        self.hourly_rate = hourly_rate
        self.monthly_working_hours = monthly_working_hours

    def calculate_salary(self):
        return self.hourly_rate * self.monthly_working_hours