import customtkinter as ctk

from pages.prestamos import PrestamosPage
from pages.estudiantes import EstudiantesPage
from pages.Libros import LibrosPage

# ---------------- CONFIG ----------------
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")


# ---------------- APP ----------------
class BibliotecaApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Sistema Biblioteca")
        self.geometry("1200x700")
        self.minsize(1000, 600)

        # ---------------- GRID ----------------
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ---------------- SIDEBAR ----------------
        self.sidebar = ctk.CTkFrame(
            self,
            width=250,
            corner_radius=0,
            fg_color="#087BFF"
        )
        self.sidebar.grid(row=0, column=0, sticky="nsw")
        self.sidebar.grid_rowconfigure(20, weight=1)

        # ---------------- LOGO ----------------
        self.logo = ctk.CTkButton(
            self.sidebar,
            text="📚 Biblioteca",
            font=("Segoe UI", 22, "bold"),
            fg_color="transparent",
            hover_color="#1c2630",
            command=self.abrir_inicio
        )
        self.logo.pack(pady=(20, 30))

        # ---------------- BOTONES ----------------

        self.btn_prestamos = self.criar_boton(
            "Prestamos",
            self.abrir_prestamos
        )

        self.btn_estudiantes = self.criar_boton(
            "Estudiantes",
            self.abrir_estudiantes
        )

        self.btn_libros = self.criar_boton(
            "Libros",
            self.abrir_Libros
        )

        # ---------------- MAIN FRAME ----------------

        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="#ffffff"
        )
        self.main_frame.grid(row=0, column=1, sticky="nsew")

        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)

        # ---------------- PAGINA INICIAL ----------------
        self.abrir_inicio()

    # ---------------- BOTONES SIDEBAR ----------------

    def criar_boton(self, texto, comando, activo=False):

        color = "#626568" if activo else "#111820"

        boton = ctk.CTkButton(
            self.sidebar,
            text=texto,
            height=45,
            anchor="w",
            fg_color=color,
            hover_color="#1c2630",
            corner_radius=0,
            command=comando
        )

        boton.pack(fill="x")

        return boton

    # ---------------- LIMPIAR MAIN ----------------

    def limpiar_main(self):

        for widget in self.main_frame.winfo_children():
            widget.destroy()

    # ---------------- PAGINA PRINCIPAL ----------------

    def abrir_inicio(self):

        self.limpiar_main()

        label = ctk.CTkLabel(
            self.main_frame,
            text="Panel principal",
            font=("Segoe UI", 30, "bold")
        )

        label.pack(pady=40)

    # ---------------- PRESTAMOS ----------------

    def abrir_prestamos(self):

        self.limpiar_main()

        pagina = PrestamosPage(self.main_frame)
        pagina.pack(fill="both", expand=True)

    # ---------------- ESTUDIANTES ----------------

    def abrir_estudiantes(self):

        self.limpiar_main()

        pagina = EstudiantesPage(self.main_frame)
        pagina.pack(fill="both", expand=True)

    # ---------------- LIBROS ----------------

    def abrir_Libros(self):

        self.limpiar_main()

        pagina = LibrosPage(self.main_frame)
        pagina.pack(fill="both", expand=True)


# ---------------- RUN ----------------
if __name__ == "__main__":

    app = BibliotecaApp()
    app.mainloop()