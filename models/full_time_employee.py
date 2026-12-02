from models.employee import Employee


class FullTimeEmployee(Employee):

    def __init__(self, employee_id, name, email, department, annual_salary):
        super().__init__(employee_id, name, email, department)
        self.annual_salary = annual_salary

    def calculate_salary(self):
        return self.annual_salary / 12