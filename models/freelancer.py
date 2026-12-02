from models.employee import Employee

class Freelancer(Employee):

    def __init__(self, employee_id, name, email, department, project_rate, project_completed):
        super().__init__(employee_id, name, email, department)
        self.project_rate = project_rate
        self.project_completed = project_completed

    def calculate_salary(self):
        return self.project_rate*self.project_completed