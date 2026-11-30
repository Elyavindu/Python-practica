import csv

from funciones_alumnos import calcular_promedio, leer_alumnos, agregar_estado, escribir_csv

NOTA_MINIMA = 6

alumnos = leer_alumnos("alumnos.csv")

if len(alumnos) == 0:
  print("No hay alumnos válidos")
  exit()

agregar_estado(alumnos)

mejor = max(alumnos, key=lambda alumno: alumno["nota"])

peor = min(alumnos, key=lambda alumno: alumno["nota"])

notas = [alumno["nota"] for alumno in alumnos]
print(f"Promedio del grupo: {calcular_promedio(notas):.2f}")
print(f"Mejor alumno: {mejor['nombre']} ({mejor['nota']})")
print(f"Peor alumno: {peor['nombre']} ({peor['nota']})")

ordenados = sorted(alumnos, key=lambda alumno: alumno["nota"], reverse=True)

for posicion, alumno in enumerate(ordenados, start=1):
   print(f"#{posicion}. {alumno['nombre']}: {alumno['nota']}")
   
escribir_csv(alumnos,"salida.csv")