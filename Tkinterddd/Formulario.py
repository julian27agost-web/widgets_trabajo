import tkinter as Ventana

class Interfaz:
    def __init__(self, color, titulo):
        self.color = color
        self.titulo = titulo

    def crear_formulario(self):
        formulario = Ventana.Tk()
        formulario.title(self.titulo)
        formulario.config(bg=self.color, height=500, width=500)
        return formulario

    def crear_preguntas(self, formulario, pregunta1, pregunta2):
        label_p1 = Ventana.Label(formulario, text=pregunta1)
        label_p1.pack()
        entry_r1 = Ventana.Entry(formulario)
        entry_r1.pack()

        label_p2 = Ventana.Label(formulario, text=pregunta2)
        label_p2.pack()
        entry_r2 = Ventana.Entry(formulario)
        entry_r2.pack()

        # ---- Checkbutton ----
        check_var = Ventana.BooleanVar()
        check = Ventana.Checkbutton(formulario, text="Acepto términos", variable=check_var)
        check.pack()

        # ---- Radiobutton ----
        radio_var = Ventana.StringVar()

        radio1 = Ventana.Radiobutton(formulario, text="Opción 1", variable=radio_var, value="op1")
        radio1.pack()
        radio2 = Ventana.Radiobutton(formulario, text="Opción 2", variable=radio_var, value="op2")
        radio2.pack()
        radio3 = Ventana.Radiobutton(formulario, text="Opción 3", variable=radio_var, value="op3")
        radio3.pack()

        # ---- Listbox ----
        listbox = Ventana.Listbox(formulario)
        listbox.insert(1, "Item 1")
        listbox.insert(2, "Item 2")
        listbox.insert(3, "Item 3")
        listbox.pack()

        # ---- Message ----
        mensaje = Ventana.Message(formulario, text="Este es un mensaje largo que se ajusta solo al ancho del formulario", aspect=300)
        mensaje.pack()

        # ---- Menu ----
        barra_menu = Ventana.Menu(formulario)
        formulario.config(menu=barra_menu)

        submenu_archivo = Ventana.Menu(barra_menu)
        barra_menu.add_cascade(label="Archivo", menu=submenu_archivo)
        submenu_archivo.add_command(label="Nuevo")
        submenu_archivo.add_command(label="Abrir")
        submenu_archivo.add_command(label="Salir")

        # ---- Menubutton ----
        menu_boton = Ventana.Menubutton(formulario, text="Opciones")
        menu_boton.pack()
        submenu_opciones = Ventana.Menu(menu_boton)
        menu_boton.config(menu=submenu_opciones)
        submenu_opciones.add_command(label="Opción A")
        submenu_opciones.add_command(label="Opción B")

        # ---- Frame ----
        frame = Ventana.Frame(formulario, bg="lightblue", height=80, width=200)
        frame.pack()
        label_dentro_frame = Ventana.Label(frame, text="Soy un label dentro del Frame", bg="lightblue")
        label_dentro_frame.pack()

        # ---- Canvas ----
        canvas = Ventana.Canvas(formulario, bg="white", height=100, width=200)
        canvas.pack()
        canvas.create_rectangle(20, 20, 100, 80, fill="pink")
        canvas.create_oval(110, 20, 180, 80, fill="lightgreen")
        canvas.create_line(0, 50, 200, 50, fill="blue")

        boton_enviar = Ventana.Button(formulario, text="Registrar", command="activa_evento -click")
        boton_enviar.pack()
        boton_borrar = Ventana.Button(formulario, text="Borrar campos", command="evento_click")
        boton_borrar.pack()