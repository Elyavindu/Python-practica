class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def estado(self):
        return "Aprobado" if self.nota >= NOTA_MINIMA else "Desaprobado"

    def __str__(self):
        return f"{self.nombre}: {self.nota} - {self.estado()}"

NOTA_MINIMA = 6

