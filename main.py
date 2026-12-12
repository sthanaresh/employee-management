from models.freelancer import Freelancer
from models.full_time_employee import FullTimeEmployee
from models.part_time_employee import PartTimeEmployee
from managers.employee_manager import EmployeeManager
from storage.json_storage import JsonStorage

storage = JsonStorage()
try:
    employees = storage.load_data()
    manager = EmployeeManager(employees)
    print(f"\n{len(employees)} employee(s) loaded successfully.")

except (ValueError, OSError) as error:
    print(f"\nUnable to load employee data: {error}")
    print("Application cannot start safely.")


# Display menu
def display_menu():
    print("\n" + "=" * 40)
    print("       EMPLOYEE MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Find Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Search by Department")
    print("7. Calculate Total Payroll")
    print("8. Exit")
    print("=" * 40)


# Add employee
def add_employee():
    print("\n--- ADD EMPLOYEE ---")

    try:
        print("\n Employee Type:")
        print("1. Full-time")
        print("2. Part-time")
        print("3. Freelancer")
        employee_type = input("\nSelect employee type: ")

        employee_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        email = input("Enter Email: ")
        department = input("Enter Department: ")

        if employee_type == "1":

            annual_salary = float(input("Enter Annual Salary: "))

            employee = FullTimeEmployee(
                employee_id, name, email, department, annual_salary
            )

        elif employee_type == "2":

            hourly_rate = float(input("Enter Hourly Rate: "))
            working_hours = float(input("Enter Monthly Working Hours: "))

            employee = PartTimeEmployee(
                employee_id, name, email, department,
                hourly_rate, working_hours
            )

        elif employee_type == "3":

            project_rate = input("Enter Project Rate: ")
            project_completed = float(input("Enter Project Completed: "))

            employee = Freelancer(
                employee_id, name, email, department,
                project_rate, project_completed
            )

        else:
            print("Invalid employee type!")
            return

        manager.add_employee(employee)
        storage.save_changes(manager.employees)

        print("\nEmployee added successfully!")

    except ValueError as error:
        print(f"Error: {error}")

def view_all_employees():
    print("\n--- ALL EMPLOYEES ---")

    all_employees = manager.get_all_employees()

    if not employees:
        print("No employees found.")
        return

    for employee in all_employees:
        employee.display_info()

        print(f"Monthly Salary: €{employee.calculate_salary():.2f}")
        print("-" * 30)

def find_employee():
    print("\n--- FIND EMPLOYEE ---")
    try:
        employee_id = int(input("Enter Employee ID: "))

        employee = manager.find_employee(employee_id)

        if employee:
            employee.display_info()
            print(f"Monthly Salary: €{employee.calculate_salary():.2f}")
        else:
            print("Employee not found.")

    except ValueError:
        print("Please enter a valid employee ID.")

def update_employee():
    print("\n--- UPDATE EMPLOYEE ---")
    try:
        employee_id = int(input("Enter Employee ID: "))

        employee = manager.find_employee(employee_id)

        if employee is None:
            print("Employee not found.")
            return

        print("\nLeave a field empty to keep its current value.")

        name = input(f"Enter New Name [{employee.name}]: ")
        email = input(f"Enter New Email [{employee.email}]: ")
        department = input(
            f"Enter New Department [{employee.department}]: "
        )

        updates = {}

        if name:
            updates["name"] = name

        if email:
            updates["email"] = email

        if department:
            updates["department"] = department

        if not updates:
            print("No changes made.")
            return

        manager.update_employee(employee_id, **updates)

        storage.save_changes(manager.get_all_employees())

        print("Employee updated successfully!")

    except ValueError as error:
        print(f"Error: {error}")

def delete_employee():
    print("\n--- DELETE EMPLOYEE ---")
    try:
        employee_id = int(input("Enter Employee ID: "))
        employee = manager.find_employee(employee_id)
        if employee is None:
            print("Employee not found.")
            return
        confirmation = input(
            f"Are you sure you want to delete {employee.name}? (y/n): "
        )
        if confirmation.lower() == "y":

            manager.delete_employee(employee_id)

            storage.save_changes(manager.get_all_employees())

            print("Employee deleted successfully!")

        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid employee ID.")

def search_by_department():
    print("\n--- SEARCH BY DEPARTMENT ---")

    department = input("Enter Department: ")

    employees = manager.search_by_department(department)

    if not employees:
        print("No employees found in this department.")
        return

    for employee in employees:
        employee.display_info()
        print(f"Monthly Salary: €{employee.calculate_salary():.2f}")
        print("-" * 30)

def calculate_total_payroll():
    print("\n--- TOTAL PAYROLL ---")
    total = manager.calculate_total_payroll()
    print(f"Total Monthly Payroll: €{total:.2f}")


while True:

    display_menu()

    choice = input("Enter your choice (1-8): ").strip()

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_all_employees()

    elif choice == "3":
        find_employee()

    elif choice == "4":
        update_employee()

    elif choice == "5":
        delete_employee()

    elif choice == "6":
        search_by_department()

    elif choice == "7":
        calculate_total_payroll()

    elif choice == "8":
        print("\nThank you for using Employee Management System!")
        break

    else:
        print("\nInvalid choice! Please select between 1 and 8.")




