from services.database import get_connection
from services.employee_repository import EmployeeRepository

class UnitOfWork:
    def __enter__(self):
        self.conn = get_connection()
        self.employee = EmployeeRepository(self.conn)
        self._committed = False
        return self

    def commit(self):
        self.conn.commit()
        self._committed = True

    def __exit__(self, exc_type, exc, tb):
        try:
            if exc_type is None or not self._committed:
                self.conn.rollback()
        finally:
            self.conn.close()

        return False