from models.employee import Employee

class EmployeeRepository:
    def __init__(self, conn):
        self.conn = conn

    def register_employee(self, f_name: str, l_name: str, cpf: str, email: str, phone: str, birth: str) -> Employee:
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO employees (f_name, l_name, cpf, email, phone, birth, e_role)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (cpf) DO NOTHING
                RETURNING id, f_name, l_name, cpf, email, phone, birth, e_role
                """, (f_name, l_name, cpf, email, phone, birth, "standard"))

            row = cur.fetchone()

            if row is None:
                return None

        return Employee(*row)

    def search_all_employees(self) -> list[Employee]:
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT id, f_name, l_name, cpf, email, phone, birth, e_role
                FROM employees
                """)

            rows = cur.fetchall()

            if rows is None:
                return None

        return [Employee(*r) for r in rows]

    def search_employees_by_name(self, name: str) -> list[Employee]:
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT *
                FROM employees
                WHERE f_name = %s
                """, (name,))

            row = cur.fetchone()

            if row is None:
                return None

        return [Employee(*row)]  

    def search_employees_by_cpf(self, cpf: str) -> list[Employee]:
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT *
                FROM employees
                WHERE cpf = %s
                """, (cpf,))

            row = cur.fetchone()

            if row is None:
                return None

        return [Employee(*row)]

    def search_employees_by_email(self, email: str) -> list[Employee]:
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT *
                FROM employees
                WHERE email = %s
                """, (email,))

            row = cur.fetchone()

            if row is None:
                return None

        return [Employee(*row)]

    def search_employees_by_phone(self, phone: str) -> list[Employee]:
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT *
                FROM employees
                WHERE phone = %s
                """, (phone,))

            row = cur.fetchone()

            if row is None:
                return None

        return [Employee(*row)]

    def delete_employee(self, id: int) -> Employee:
        with self.conn.cursor() as cur:
            cur.execute("""
                DELETE FROM employees
                WHERE id = %s
                RETURNING id, f_name, l_name, cpf, email, phone, birth, e_role 
                """, (id,))
            row = cur.fetchone()

            if row is None:
                return None

        return Employee(*row)