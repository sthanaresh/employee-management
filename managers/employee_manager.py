class EmployeeManager:

    def __init__(self, employees_list):
        self.employees= employees_list

    # Add a new employee
    def add_employee(self, employee):

        # Check for duplicate employee ID
        if self.find_employee(employee.employee_id):
            raise ValueError(f"Employee ID {employee.employee_id} already exists.")

        self.employees.append(employee)
        return True

    # Get all employees
    def get_all_employees(self):
        return self.employees

    # Find employee by ID
    def find_employee(self, employee_id):

        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee

        return None

    # Update employee information
    def update_employee(self, employee_id, **kwargs):

        employee = self.find_employee(employee_id)

        if employee is None:
            return False

        allowed_fields = ["name", "email", "department"]

        for field, value in kwargs.items():
            if field not in allowed_fields:
                raise ValueError(f"Cannot update field: {field}")

            setattr(employee, field, value)

        return True

    # Delete employee
    def delete_employee(self, employee_id):

        employee = self.find_employee(employee_id)

        if employee is None:
            return False

        self.employees.remove(employee)
        return True

    # Search employees by department
    def search_by_department(self, department):

        return [
            employee for employee in self.employees
            if employee.department.lower() == department.lower()
        ]

    # Calculate total payroll
    def calculate_total_payroll(self):

        total_payroll = 0

        for employee in self.employees:
            total_payroll += employee.calculate_salary()

        return total_payroll