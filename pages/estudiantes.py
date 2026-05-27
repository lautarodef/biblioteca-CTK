import customtkinter as ctk

class EstudiantesPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#ffffff")

        titulo = ctk.CTkLabel(
            self,
            text="Página de Estudiantes",
            font=("Segoe UI", 28, "bold")
        )
        titulo.pack(pady=20)

        buscador = ctk.CTkEntry(
            self,
            placeholder_text="Buscar estudiante..."
        )
        buscador.pack(pady=10)

        lista = ctk.CTkTextbox(
            self,
            width=700,
            height=400
        )
        lista.pack(pady=20)