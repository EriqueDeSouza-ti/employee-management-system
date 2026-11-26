import flet as ft
from ui.employee_page import EmployeePage

def main(page: ft.Page):
    EmployeePage(page).build()

if __name__ == "__main__":
    ft.run(main)
