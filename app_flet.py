import flet as ft
from ir_calc import calcular_ir

def main(page: ft.Page):
    page.title = "Calculadora IRPF"
    page.vertical_alignment = "start"
    page.window_width = 380
    page.window_height = 720

    salario = ft.TextField(label="Salário bruto (R$)", keyboard_type=ft.KeyboardType.NUMBER)
    dependentes = ft.TextField(label="Número de dependentes", keyboard_type=ft.KeyboardType.NUMBER)
    usar_simplificado = ft.Checkbox(label="Usar desconto simplificado (R$ 528)")
    resultado = ft.Column([], tight=True)

    def calcular(e):
        try:
            s = float(salario.value.replace(",",".")) if salario.value else 0.0
            d = int(float(dependentes.value)) if dependentes.value else 0
        except:
            return

        r = calcular_ir(s, d, usar_simplificado.value)
        resultado.controls.clear()
        resultado.controls.append(ft.Text(f"IR devido: R$ {r.imposto_liquido:.2f}"))
        resultado.controls.append(ft.Text(f"Salário líquido: R$ {r.salario_liquido:.2f}"))
        page.update()

    page.add(ft.Column([salario, dependentes, usar_simplificado,
                        ft.ElevatedButton(text="Calcular", on_click=calcular),
                        resultado]))

if __name__ == '__main__':
    ft.app(target=main, view=ft.WEB_BROWSER)
