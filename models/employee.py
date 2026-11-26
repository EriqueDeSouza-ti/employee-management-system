from dataclasses import dataclass

@dataclass
class Employee:
    id: int
    f_name: str
    l_name: str
    cpf   : str
    email : str
    phone : str
    birth : str
    e_role: str="standard"