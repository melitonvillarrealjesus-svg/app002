import flet as ft
import time
from email.mime import image
from calendar import _spacing


def main(page: ft.Page):
    page.title="¿me perdonas?"
    page.bgcolor=ft.Colors.WHITE
    page.horizontal_alignment=ft.CrossAxisAlignment.CENTER
    page.vertical_alignment=ft.MainAxisAlignment.CENTER
    
    
    label=ft.Text(
        "¿me perdonas?",
        Style=ft.TextStyle(size=40,weight="bold")
        )
    image.ft.image(src=triste.png,width=200,height=200)
    
    button_yes=ft.ElevatedButton(text="si",color=ft.Colors.BLUE,widht=100,height=50)
    button_no=ft.ElevatedButton(text="no",color=ft.Colors.RED,widht=100,heihgt=50)
    button_maybe=ft.ElevatedButton(text="quizas",color=ft.Colors.GREEN,widht=100,height=50)
    
    def no_click(e):
        button_yes.width+=20
        button_yes.height+=10
        
    def yes_click(e):
        image.src="feliz.png"
        imagex.update()
        
    def maybe_click(e):
        image.src="Quiza.png"
        imagex.update()
        
        
        time.sleep(2)
        resset_app
        
    def resset_app():
        image.src="triste.png"
        button_yes.widht=100
        button_yes.height=50
        pagex.update()
        
        button_no.on_click=no_click
        button_yes.on_click=yes_click
        button_maybe.on_click=maybe_click
        
    
    
    
    
    page.add(
        ft.Column(
            [label,
            image,
            ft.Row([
                button_yes,
                button_no,
                button_maybe
            ],
                    alignment=ft.MainAxisAlignment.CENTER
                    )
            ],
            alignment=ft.MainAxisAlignment.CENTER
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
            spacing=20,
        )
    )


ft.app(main)
