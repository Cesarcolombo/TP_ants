import flet as ft

def main(page: ft.Page):
    page.title = "test 1"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    titre = ft.Text("Visualisation de l'algorithme", size=24, weight="bold")
    bouton = ft.Button( "cliquez-moi", on_click=lambda e: print("test"))
    textfield1 = ft.TextField(label= "titre de la case",value="son contenu",  width=150)
    textfield2 = ft.TextField( width=150)
    textfield3 = ft.TextField( width=150)
    container = ft.Container(width= 600, height= 500, bgcolor = "lightblue", border=ft.border.all(2,"blue"))
    text1= ft.Text("prêt à démarrer", size = 16,color = "green")
    page.add(ft.Column([titre, bouton, ft.Row([ textfield1, textfield2, textfield3]), container, text1, ]))

ft.run(main)

