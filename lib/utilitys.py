from services.employee_service import EmployeeService
from models.employee import Employee
from datetime import date

def check_cpf(cpf: str) -> str:
    new_cpf = cpf.replace(".", "").replace("-", "")
    set_cpf = ""
    count = 0

    for c in new_cpf:
        if c.isnumeric():
            set_cpf += c
            count += 1

            if count == 3:
                set_cpf += "."
            elif count == 6:
                set_cpf += "."
            elif count == 9:
                set_cpf += "-"
        else:
            raise ValueError("CPF inválido!")
    if len(set_cpf) != 14:
        raise ValueError("CPF Inválido!")

    return set_cpf

def check_email(email: str) -> str:
    emails = ("@gmail.com", "@outlook.com", "@hotmail.com", "@live.com")
    get_index = next((i for i, c in enumerate(email) if c == "@"), None)

    if get_index is None:
        raise ValueError("Email inválido!")
    if email[get_index::] in emails:
        return email
    else:
        raise ValueError("Email inválido!")

def check_phone(phone: str) -> str:
    new_phone = phone.replace("(", "").replace(")", "").replace(" ", "").replace("-", "")
    set_phone = ""
    count = 0
    
    for c in new_phone:
        if c.isnumeric():
            match count:
                case 0:
                    set_phone += "("
                case 2:
                    set_phone += ") "
                case 7:
                    set_phone += "-"
            set_phone += c
        else:
            raise ValueError("Número de telefone inválido!")
        count += 1

    if len(set_phone) != 15:
        raise ValueError("Número de telefone inválido!")

    return set_phone

def check_birth(birth: str) -> str:
    new_birth = birth.replace("/", "").replace("-", "")
    set_birth = ""
    count = 0

    for c in new_birth:
        if c.isnumeric():
            match count:
                case 2:
                    set_birth += "-"
                case 4:
                    set_birth += "-"
            set_birth += c
            count += 1
        else:
            raise ValueError("Data de nascimento inválido!")

    if len(set_birth) != 10:
        raise ValueError("Data de nascimento inválido!")

    return set_birth

def format_birth(birth: date) -> str:
    return str(birth.strftime("%d/%m/%Y"))

def search_employees(criterion: str, value: str, service: EmployeeService) -> list[Employee]:
    match criterion:
        case "name":
            return service.search_employees_by_name(value.capitalize())
        case "cpf":
            cpf = check_cpf(value)
            return service.search_employees_by_cpf(cpf)
        case "email":
            email = check_email(value)
            return service.search_employees_by_email(email)
        case "phone":
            phone = check_phone(value)
            return service.search_employees_by_phone(phone)

