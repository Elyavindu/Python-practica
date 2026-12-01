import csv

from funciones_alumnos import calcular_promedio, leer_alumnos, escribir_csv

from alumno import Alumno

NOTA_MINIMA = 6

alumnos = leer_alumnos("alumnos.csv")

if len(alumnos) == 0:
  print("No hay alumnos válidos")
  exit()

mejor = max(alumnos, key=lambda a: a.nota)

peor = min(alumnos, key=lambda a: a.nota)

notas = [alumno.nota for alumno in alumnos]
print(f"Promedio del grupo: {calcular_promedio(notas):.2f}")
print(f"Mejor alumno: {mejor.nombre} ({mejor.nota})")
print(f"Peor alumno: {peor.nombre} ({peor.nota})")

ordenados = sorted(alumnos, key=lambda a: a.nota, reverse=True)

for posicion, alumno in enumerate(ordenados, start=1):
   print(f"#{posicion}. {alumno.nombre}: {alumno.nombre}")

escribir_csv(alumnos,"salida1.csv")