import csv

from alumno import Alumno

NOTA_MINIMA = 6

def calcular_promedio(notas):
   return sum(notas) / len(notas)

def leer_alumnos(ruta):
   alumnos = []
   try:
    with open(ruta, newline="", encoding="utf-8-sig") as archivo:
     lector = csv.DictReader(archivo)
     for fila in lector:
         try:
          alumnos.append(Alumno(fila["nombre"], int(fila["nota"])))
         except (ValueError, TypeError, KeyError):
          print("fila inválida:", fila)
   except FileNotFoundError:
    print("archivo inexistente")
    exit()
   return alumnos

def agregar_estado(alumnos):
 for alumno in alumnos:
    alumno.estado(alumnos)

def escribir_csv(alumnos, ruta):
    with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=["nombre", "nota", "estado"])
        escritor.writeheader()
        for alumno in alumnos:
            escritor.writerow({
                "nombre": alumno.nombre,
                "nota": alumno.nota,
                "estado": alumno.estado(),
            })


if __name__== "__main__":
   for alumno in leer_alumnos("alumnos.csv"):
        print(alumno)