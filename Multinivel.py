class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar_nombre(self):
        print("Nombre:", self.nombre)


class Estudiante(Persona):
    def estudiar(self):
        print(self.nombre, "esta estudiando.")


class Programador(Estudiante):
    def programar(self):
        print(self.nombre, "esta aprendiendo Python.")

alumno = Programador("Iker")

alumno.mostrar_nombre()
alumno.estudiar()
alumno.programar()
