import flet as ft


def main(page: ft.Page):
    def mostrar_mensagem(e):
        page.add(ft.Text("Hum, bolo de murango!"))

    page.bgcolor ="#fa837a"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER

    page.add(
        ft.Text("Olá, meu nome é Pica Pau"),
        ft.Image(
            src="images/Pica Pau.png",
            height=350,
            width=350,
            
        
        ),
        ft.Button(
            content="Olhe minha fala mais famosa!",
            on_click=mostrar_mensagem
            )
    )

ft.app(main)