from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

from funciones_alumnos import leer_alumnos, calcular_promedio

alumnos = leer_alumnos("alumnos.csv")

if len(alumnos) == 0:
    print("No hay alumnos válidos")
    exit()

wb = Workbook()

hoja = wb.active
hoja.title = "Alumnos"

hoja.append(["nombre", "nota", "estado"])
for alumno in alumnos:
    hoja.append([alumno.nombre, alumno.nota, alumno.estado()])

for celda in hoja[1]:
    celda.font = Font(bold=True)

hoja.column_dimensions["A"].width = 20
hoja.column_dimensions["C"].width = 15

rojo = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")

for fila in hoja.iter_rows(min_row=2):
    celda_estado = fila[2]
    if celda_estado.value == "Desaprobado":
        celda_estado.fill = rojo

ultima = hoja.max_row
hoja.append(["Promedio", f"=AVERAGE(B2:B{ultima})"])

notas = [alumno.nota for alumno in alumnos]
promedio = calcular_promedio(notas)
mejor = max(alumnos, key=lambda a: a.nota )
peor = min(alumnos, key=lambda a: a.nota)

resumen = wb.create_sheet("Resumen")
resumen.append(["promedio", round(promedio,2)])
resumen.append([f"mejor alumno:", mejor.nombre,  mejor.nota])
resumen.append([f"peor alumno:", peor.nombre,  peor.nota])
resumen.column_dimensions["A"].width = 20

wb.save("reporte.xlsx")
print("Reporte creado")