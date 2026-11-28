import csv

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

NOTA_MINIMA = 6

alumnos = leer_alumnos("alumnos.csv")

if len(alumnos) == 0:
  print("No hay alumnos válidos")
  exit()

agregar_estado(alumnos)

mejor = alumnos[0]
for alumno in alumnos:
    if alumno["nota"] > mejor["nota"]:
        mejor = alumno

notas = [alumno["nota"] for alumno in alumnos]
print(f"Promedio del grupo: {calcular_promedio(notas):.2f}")
print(f"Mejor alumno: {mejor['nombre']} ({mejor['nota']})")

escribir_csv(alumnos,"salida.csv")