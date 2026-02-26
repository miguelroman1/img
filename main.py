import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora de propinas"
    
    page.add(ft.Text("hello, word!"))

    page.add(ft.Text(
        value="Hola Mundo",
        size=24,
        color=ft.Colors.BLUE,
        weight=ft.FontWeight.BOLD,
        italic=False,
        text_align=ft.TextAlign.CENTER,
        max_lines=2,
        overflow=ft.TextOverflow.ELLIPSIS
    ))

    page.add(ft.Image(
        src="https://picsum.photos/220/220",
        width=220,
        height=220,
        fit="COVER",
        border_radius=ft.border_radius.all(10),
        repeat=ft.ImageRepeat.NO_REPEAT
    ))
    
    page.add(ft.Divider(height=10, thickness=2, color=ft.Colors.GREY_400))
    page.add(ft.Row([
        ft.VerticalDivider(width=10, thickness=2, color=ft.Colors.GREY_400),
    ]))
    
ft.run(main)
