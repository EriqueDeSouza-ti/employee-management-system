import flet as ft
from services.employee_service import EmployeeService
from services.unit_of_work import UnitOfWork
from lib.utilitys import *


class EmployeePage:
    def __init__(self, page: ft.Page):
        self.page = page
        self.first_name = ft.TextField(label="Primeiro nome", expand=True)
        self.last_name = ft.TextField(label="Último nome", expand=True)
        self.cpf = ft.TextField(label="CPF", hint_text="000.000.000-00", expand=True)
        self.email = ft.TextField(label="E-mail", keyboard_type=ft.KeyboardType.EMAIL, expand=True)
        self.phone = ft.TextField(label="Telefone", hint_text="(XX) XXXXX-XXXX",keyboard_type=ft.KeyboardType.PHONE, expand=True)
        self.birth_year = ft.TextField(label="Data de Nascimento", hint_text="DD/MM/AAAA", keyboard_type=ft.KeyboardType.NUMBER, expand=True)
        self.register_message = ft.Text()
        self.search_type = ft.Dropdown(
            label="Pesquisar por", value="name", width=210,
            options=[
                ft.dropdown.Option("name", "Nome"),
                ft.dropdown.Option("cpf", "CPF"),
                ft.dropdown.Option("email", "E-mail"),
                ft.dropdown.Option("phone", "Telefone"),
            ],
        )
        self.search_value = ft.TextField(label="Digite a informação", hint_text="Informe o dado para pesquisar...", expand=True, on_submit=self.search_employees)
        self.search_message = ft.Text()
        self.results = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO, expand=True)
        self.employees = []
        self.service = EmployeeService(UnitOfWork)

    def panel(self, content):
        return ft.Container(content=content, bgcolor=ft.Colors.WHITE, padding=24,
            border_radius=14, border=ft.Border.all(1, ft.Colors.BLACK_12))

    def build(self):
        self.page.title = "Sistema de Funcionários"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
        self.page.bgcolor = ft.Colors.GREY_100
        self.page.padding = 0
        self.page.window.width, self.page.window.height = 1180, 780
        self.page.window.min_width, self.page.window.min_height = 760, 620
        self.body = ft.Container(expand=True, padding=28)
        self.tabs = ft.Tabs(
            selected_index=0,
            length=2,
            content=ft.TabBar(
                tabs=[
                    ft.Tab(label="Registrar funcionário"),
                    ft.Tab(label="Procurar funcionários"),
                ],
            ),
            on_change=self.change_tab,
        )
        self.show_register()
        self.page.add(ft.Column([
            ft.Container(padding=ft.Padding.symmetric(horizontal=28, vertical=20),
                bgcolor=ft.Colors.INDIGO_700,
                content=ft.Row([
                    ft.Icon(ft.Icons.BADGE_OUTLINED, color=ft.Colors.WHITE, size=32),
                    ft.Column([
                        ft.Text("SISTEMA ADMINISTRATIVO", color=ft.Colors.WHITE_70, size=11),
                        ft.Text("Gestão de Funcionários", color=ft.Colors.WHITE, size=22, weight=ft.FontWeight.BOLD),
                    ], spacing=2),
                ], spacing=14)),
            self.body,
            ft.Container(content=self.tabs, padding=ft.Padding.symmetric(horizontal=18, vertical=8), bgcolor=ft.Colors.WHITE),
        ], spacing=0, expand=True))

    def change_tab(self, e):
        index = e.control.selected_index

        if index == 0:
            self.show_register()
        elif index == 1:
            self.show_search()

    def show_register(self):
        form = ft.Column([
            ft.Text("Registrar funcionário", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Preencha os dados para cadastrar um novo funcionário.", color=ft.Colors.GREY_700),
            ft.Divider(color=ft.Colors.TRANSPARENT, height=8),
            ft.Row([self.first_name, self.last_name], spacing=16),
            ft.Row([self.cpf, self.email], spacing=16),
            ft.Row([self.phone, self.birth_year], spacing=16),
            self.register_message,
            ft.Row([
                ft.OutlinedButton("Limpar campos", icon=ft.Icons.BACKSPACE_OUTLINED, on_click=self.clear_register),
                ft.Button("Registrar funcionário", icon=ft.Icons.PERSON_ADD, on_click=self.register_employee),
            ], alignment=ft.MainAxisAlignment.END),
        ], spacing=14)
        self.body.content = ft.Container(content=self.panel(ft.Container(content=form, width=820)), alignment=ft.Alignment.TOP_CENTER)
        self.page.update()

    def clear_register(self, e=None):
        for field in (self.first_name, self.last_name, self.cpf, self.email, self.phone, self.birth_year):
            field.value = ""
        self.register_message.value = ""
        self.page.update()

    def register_employee(self, e):
        data = {
            "f_name": (self.first_name.value or "").strip().capitalize(),
            "l_name": (self.last_name.value or "").strip().capitalize(),
            "cpf": (self.cpf.value or "").strip(),
            "email": (self.email.value or "").strip(),
            "phone": (self.phone.value or "").strip(),
            "birth": (self.birth_year.value or "").strip(),
        }
        if not all(data.values()):
            self.register_message.value = "Preencha todos os campos."
            self.register_message.color = ft.Colors.RED_700
            self.page.update()
            return
        try:
            f_name = data["f_name"]
            l_name = data["l_name"]
            get_cpf = check_cpf(data["cpf"])
            get_email = check_email(data["email"])
            get_phone = check_phone(data["phone"])
            get_birth = check_birth(data["birth"])
            self.service.register_employee(f_name, l_name, get_cpf, get_email, get_phone, get_birth)
            self.register_message.value = "Funcionário registrado com sucesso."
            self.register_message.color = ft.Colors.GREEN_700
            self.clear_register()
            self.register_message.value = "Funcionário registrado com sucesso."
            self.register_message.color = ft.Colors.GREEN_700
        except NotImplementedError as exc:
            self.register_message.value = str(exc)
            self.register_message.color = ft.Colors.ORANGE_800
        except Exception as exc:
            self.register_message.value = f"Não foi possível registrar: {exc}"
            self.register_message.color = ft.Colors.RED_700
        self.page.update()

    def show_search(self):
        self.results.controls = [ft.Container(
            content=ft.Text("Escolha o tipo de busca, digite a informação e clique em Procurar.", color=ft.Colors.GREY_700),
            padding=18, bgcolor=ft.Colors.INDIGO_50, border_radius=10)]
        self.body.content = ft.Column([
            ft.Text("Procurar funcionários", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Selecione o critério de pesquisa e informe o dado que deseja localizar.", color=ft.Colors.GREY_700),
            self.panel(ft.Column([
                ft.Row([self.search_type, self.search_value,
                    ft.Button("Procurar", icon=ft.Icons.SEARCH, on_click=self.search_employees)], spacing=12),
                self.search_message,
            ], spacing=14)),
            self.panel(ft.Column([
                ft.Text("Resultados", size=18, weight=ft.FontWeight.BOLD), self.results,
            ], spacing=12, expand=True)),
        ], spacing=18, expand=True, scroll=ft.ScrollMode.AUTO)
        self.page.update()

    def search_employees(self, e=None):
        criterion = self.search_type.value
        value = (self.search_value.value or "").strip()
        try:
            if not value:
                self.employees = self.service.search_all_employees()
            else:
                self.employees = search_employees(criterion.lower(), value, self.service)
            message = "Nenhum" if self.employees is None else len(self.employees)
            self.search_message.value = f"{message} funcionário(s) encontrado(s)."
            self.search_message.color = ft.Colors.GREEN_700
            self.render_results()
        except NotImplementedError as exc:
            self.search_message.value = str(exc)
            self.search_message.color = ft.Colors.ORANGE_800
        except Exception as exc:
            self.search_message.value = f"Erro na pesquisa: {exc}"
            self.search_message.color = ft.Colors.RED_700
        self.page.update()

    def render_results(self):
        if not self.employees or self.employees is None:
            self.results.controls = [ft.Container(
                content=ft.Column([
                    ft.Icon(ft.Icons.PERSON_SEARCH, size=40, color=ft.Colors.GREY_500),
                    ft.Text("Nenhum funcionário encontrado.", color=ft.Colors.GREY_700),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
                padding=24, alignment=ft.Alignment.CENTER)]
            return
        rows = []
        for employee in self.employees:
            emp_id = employee.id
            rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(str(emp_id))),
                ft.DataCell(ft.Text(str(employee.f_name))),
                ft.DataCell(ft.Text(str(employee.l_name))),
                ft.DataCell(ft.Text(str(employee.cpf))),
                ft.DataCell(ft.Text(str(employee.email))),
                ft.DataCell(ft.Text(str(employee.phone))),
                ft.DataCell(ft.Text(format_birth(employee.birth))),
                ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color=ft.Colors.RED_600,
                    tooltip="Remover funcionário",
                    on_click=lambda e, employee_id=emp_id: self.confirm_remove(employee_id))),
            ]))
        table = ft.DataTable(columns=[
            ft.DataColumn(ft.Text("ID")), ft.DataColumn(ft.Text("Primeiro nome")),
            ft.DataColumn(ft.Text("Último nome")), ft.DataColumn(ft.Text("CPF")),
            ft.DataColumn(ft.Text("E-mail")), ft.DataColumn(ft.Text("Telefone")),
            ft.DataColumn(ft.Text("Data de nasc.")), ft.DataColumn(ft.Text("Ações")),
        ], rows=rows, column_spacing=20, heading_row_height=48, data_row_min_height=54)
        self.results.controls = [ft.Row([table], scroll=ft.ScrollMode.AUTO)]

    def confirm_remove(self, employee_id):
        dialog = ft.AlertDialog(modal=True, title=ft.Text("Remover funcionário"),
            content=ft.Text(f"Deseja realmente remover o funcionário de ID {employee_id}? Essa ação não poderá ser desfeita."),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.page.pop_dialog()),
                ft.Button("Remover", bgcolor=ft.Colors.RED_700, color=ft.Colors.WHITE,
                    on_click=lambda e: self.remove_employee(employee_id)),
            ], actions_alignment=ft.MainAxisAlignment.END)
        self.page.show_dialog(dialog)

    def remove_employee(self, employee_id):
        self.page.pop_dialog()
        try:
            employee = self.service.delete_employee(employee_id)
            self.search_message.value = f"Funcionário {employee.f_name + employee.l_name} removido."
            self.search_message.color = ft.Colors.GREEN_700
            self.search_employees()
        except NotImplementedError as exc:
            self.search_message.value = str(exc)
            self.search_message.color = ft.Colors.ORANGE_800
            self.page.update()
        except Exception as exc:
            self.search_message.value = f"Erro ao remover funcionário: {exc}"
            self.search_message.color = ft.Colors.RED_700
            self.page.update()
