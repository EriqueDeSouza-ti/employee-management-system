from services.unit_of_work import UnitOfWork
from models.employee import Employee

class EmployeeService:
    def __init__(self, uow_factory=UnitOfWork):
        self.uow_factory = uow_factory

    def register_employee(self, f_name: str, l_name: str, cpf: str, email: str, phone: str, birth: str) -> Employee:
        with self.uow_factory() as uow:
            employee = uow.employee.register_employee(f_name, l_name, cpf, email, phone, birth)

            if employee is None:
                print("None")
                return None
            uow.commit()
        return employee
            
    def search_all_employees(self) -> list[Employee]:
        with self.uow_factory() as uow:
            employees = uow.employee.search_all_employees()

            if employees is None:
                return None

        return employees

    def search_employees_by_name(self, name: str) -> list[Employee]:
        with self.uow_factory() as uow:
            employees = uow.employee.search_employees_by_name(name)

            if employees is None:
                return None

        return employees

    def search_employees_by_cpf(self, cpf: str) -> list[Employee]:
        with self.uow_factory() as uow:
            employees = uow.employee.search_employees_by_cpf(cpf)

            if employees is None:
                return None

        return employees
    
    def search_employees_by_email(self, email: str) -> list[Employee]:
        with self.uow_factory() as uow:
            employees = uow.employee.search_employees_by_email(email)

            if employees is None:
                return None

        return employees

    def search_employees_by_phone(self, phone: str) -> list[Employee]:
        with self.uow_factory() as uow:
            employees = uow.employee.search_employees_by_phone(phone)

            if employees is None:
                return None

        return employees

    def delete_employee(self, id: int) -> Employee:
        with self.uow_factory() as uow:
            employee = uow.employee.delete_employee(id)

            if employee is None:
                return None

            uow.commit()

        return employee

