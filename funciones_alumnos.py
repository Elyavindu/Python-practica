import csv 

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
          alumnos.append({"nombre": fila["nombre"], "nota": int(fila["nota"])})
         except (ValueError, TypeError, KeyError):
          print("fila inválida:", fila)
   except FileNotFoundError:
    print("archivo inexistente")
    exit()
   return alumnos

def agregar_estado(alumnos):
 for alumno in alumnos:
    alumno["estado"] = "Aprobado" if alumno["nota"] >= NOTA_MINIMA else "Desaprobado"

def escribir_csv(alumnos, ruta):
  with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=["nombre", "nota", "estado"])
    escritor.writeheader()
    escritor.writerows(alumnos)


if __name__== "__main__":
  print(calcular_promedio([7, 8, 9]))