import tkinter as tk
from PIL import ImageTk, Image as PILImage


class ImageSelectionUI:
    """Maneja la interfaz gráfica para seleccionar una palabra."""

    def __init__(self, image_path, options, on_close=None):
        """
        Inicializa la UI con una imagen y opciones.

        :param image_path: Ruta de la imagen a mostrar.
        :param options: Lista de palabras para los radio buttons.
        :param on_close: (opcional) función callback al cerrar.
        """
        self.image_path = image_path
        self.options = options
        self.on_close = on_close
        self.selected_word = ""
        self.root = tk.Tk()
        self.var = tk.StringVar(value=options[0] if options else "Otro")
        self.entry_other = None
        self._setup_ui()

    def _setup_ui(self):
        """Configura los elementos de la interfaz gráfica."""
        self.root.title("Selección de palabra")
        self.root.geometry("660x300")
        self.root.resizable(False, False)

        # Imagen
        self._create_image_label()

        # Opciones
        frame_options = tk.Frame(self.root)
        frame_options.grid(row=0, column=1, sticky="n", padx=5, pady=5)

        self._crear_select_palabras(frame_options)
        self._crear_botones()

    def _create_image_label(self):
        """Muestra la imagen en un label."""
        try:
            # Abrir la imagen original
            img = PILImage.open(self.image_path)
            
            # Redimensionar la imagen para que quepa en el área deseada
            img.thumbnail((250, 250), PILImage.Resampling.LANCZOS)

            # Crear un lienzo blanco donde se pegará la imagen centrada
            canvas = PILImage.new("RGB", (350, 200), "white")
            x_offset = (350 - img.width) // 2
            y_offset = (200 - img.height) // 2
            canvas.paste(img, (x_offset, y_offset))

            # Convertir el lienzo a un objeto PhotoImage para Tkinter
            self.photo = ImageTk.PhotoImage(canvas)

            # Crear y mostrar el label con la imagen
            label = tk.Label(self.root, image=self.photo, bg="white",  relief="solid", borderwidth=1)  # type: ignore
            label.grid(row=0, column=0, padx=30, pady=10, sticky="n")

        except Exception as e:
            print(f"Error al cargar la imagen: {e}")
            tk.Label(
                self.root,
                text="No se pudo cargar la imagen",
                fg="red"
            ).grid(row=0, column=0, padx=10, pady=10, sticky="n")

    def _confirm(self):
        """Confirma la selección."""
        selected = self.var.get()
        if selected == "Otro" and self.entry_other is not None:
            selected = self.entry_other.get().strip()
        self.selected_word = selected or ""
        if self.on_close:
            self.on_close(self.selected_word)
        self.root.destroy()

    def _cancel(self):
        """Cancela la selección."""
        self.selected_word = ""
        if self.on_close:
            self.on_close(None)
        self.root.destroy()

    def get_result(self):
        """Inicia la UI y retorna la palabra seleccionada."""
        self.root.mainloop()
        return self.selected_word

    def _crear_botones(self):
        frame_buttons = tk.Frame(self.root)
        frame_buttons.grid(row=1, column=0, columnspan=2, pady=15)

        tk.Button(
            frame_buttons, text="Confirmar", command=self._confirm, width=12,
            bg="#4CAF50", fg="white"
        ).pack(side="left", padx=10)

        tk.Button(
            frame_buttons, text="Olvidar", command=self._cancel, width=12,
            bg="#F44336", fg="white"
        ).pack(side="left", padx=10)

    def _crear_select_palabras(self, frame_options):
        tk.Label(
            frame_options,
            text="Elige la versión de esta palabra:",
            font=("Segoe UI", 10, "bold"),
            wraplength=250
        ).pack(anchor="w", pady=(0, 10))

        for option in self.options:
            tk.Radiobutton(frame_options, text=option, value=option, variable=self.var).pack(anchor="w")

        tk.Radiobutton(frame_options, text="Otro", value="Otro", variable=self.var).pack(anchor="w")

        self.entry_other = tk.Entry(frame_options, width=30)
        self.entry_other.pack(anchor="w", pady=5)
