import customtkinter as ctk

class PrestamosPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#ffffff")

        titulo = ctk.CTkLabel(
            self,
            text="Página de Prestamos",
            font=("Segoe UI", 28, "bold")
        )
        titulo.pack(pady=20)

        # EJEMPLO CONTENIDO
        boton = ctk.CTkButton(
            self,
            text="Nuevo Prestamo"
        )
        boton.pack(pady=10)

        tabla = ctk.CTkTextbox(
            self,
            width=700,
            height=400
        )
        tabla.pack(pady=20)

        tabla.insert("end", "Acá van los préstamos...")