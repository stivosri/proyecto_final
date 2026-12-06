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
