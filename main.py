# PRUEBA COMPLETA EJERCICIO
# Proyecto Integrador Final - Python y Análisis de Datos
# UNIMINUTO
# Empresa ficticia: Distribuciones Andina S.A.S.

import csv
import statistics
from pathlib import Path
import matplotlib.pyplot as plt

# ---------- RF-01: Presentación del programa ----------
print("==========================================================")
print(" GESTOR DE SOLICITUDES ADMINISTRATIVAS")
print(" Distribuciones Andina S.A.S.")
print("==========================================================")
print("Este programa permite consultar solicitudes administrativas,")
print("ver un resumen y revisar cuáles requieren seguimiento.")

# ---------- RF-03: Crear la lista general ----------
solicitudes = []

# ---------- RF-06: Definir los estados y preparar los grupos ----------
estados_permitidos = ("Pendiente", "En proceso", "Finalizada", "Cancelada")
solicitudes_por_estado = {}
for estado_permitido in estados_permitidos:
    solicitudes_por_estado[estado_permitido] = []

# ---------- RF-02: Lectura de datos ----------
ruta_csv = Path(__file__).resolve().parent / "solicitudes.csv"
with open(ruta_csv, "r", encoding="utf-8-sig", newline="") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        # RF-05: Limpiar los textos.
        fila["id_registro"] = fila["id_registro"].strip()
        fila["actividad"] = fila["actividad"].strip()
        fila["area"] = fila["area"].strip()
        fila["categoria"] = fila["categoria"].strip()
        fila["prioridad"] = fila["prioridad"].strip()
        fila["estado"] = fila["estado"].strip()
        seguimiento = fila["requiere_seguimiento"].strip().lower()

        # RF-04: Convertir los tipos de datos.
        fila["dias_gestion"] = int(fila["dias_gestion"])
        fila["horas_dedicadas"] = float(fila["horas_dedicadas"])
        fila["requiere_seguimiento"] = seguimiento == "sí" or seguimiento == "si"

        # RF-03: Guardar el registro en la lista general.
        solicitudes.append(fila)

        # RF-06: Validar y clasificar por estado.
        estado = fila["estado"]
        if estado in estados_permitidos:
            solicitudes_por_estado[estado].append(fila)
        else:
            print("Estado no permitido en", fila["id_registro"], ":", estado)

# ---------- RF-08 y RF-09: Preparar los datos del resumen ----------
dias_gestion = []
categorias_unicas = set()
for solicitud in solicitudes:
    dias_gestion.append(solicitud["dias_gestion"])
    categorias_unicas.add(solicitud["categoria"])

# ---------- RF-11: Menú interactivo ----------
opcion = ""
while opcion != "4":
    print()
    print("Opciones disponibles:")
    print("1. Ver resumen")
    print("2. Consultar solicitud por ID")
    print("3. Listar solicitudes que requieren seguimiento")
    print("4. Salir")
    opcion = input("Elige una opción (1 a 4): ").strip()

    if opcion == "1":
        # RF-07: Cantidades y porcentajes por estado.
        total_solicitudes = len(solicitudes)
        print()
        print("Total de solicitudes:", total_solicitudes)
        if total_solicitudes > 0:
            print("Resumen de solicitudes por estado:")
            for estado in estados_permitidos:
                cantidad = len(solicitudes_por_estado[estado])
                porcentaje = (cantidad / total_solicitudes) * 100
                print(f"{estado}: {cantidad} solicitudes ({porcentaje:.2f} %)")
