# -------- Codigo Principal --------
from Formulario import Interfaz

dato_color = input("escribe el color: ")
dato_titulo = input("escriba el nombre de la interfaz: ")
pregunta1 = input("escriba la pregunta 1: ")
pregunta2 = input("escriba la pregunta 2: ")

obj_formulario = Interfaz(dato_color, dato_titulo)
formulario_usuario = obj_formulario.crear_formulario()

obj_formulario.crear_preguntas(formulario_usuario, pregunta1, pregunta2)

formulario_usuario.mainloop()