# Proyecto Integrador Final - Python y Análisis de Datos
# UNIMINUTO
# Gestor de solicitudes administrativas
# Empresa ficticia: Distribuciones Andina S.A.S.

# ---------- RF-01: Presentación del programa ----------

# Nombre del programa
print("   GESTOR DE SOLICITUDES ADMINISTRATIVAS")
print("   Distribuciones Andina S.A.S.")

# Breve descripción
print("Este programa lee las solicitudes internas del área administrativa,")
print("permite consultarlas y muestra un resumen con indicadores y un")
print("gráfico para facilitar su seguimiento.")

# Opciones disponibles
print("Opciones disponibles:")
print("   1. Ver resumen")
print("   2. Consultar solicitud por ID")
print("   3. Listar solicitudes que requieren seguimiento")
print("   4. Salir")

# ---------- RF-02: Lectura de datos y RF-03: Organización de registros----------
import csv

# Crear una lista vacía para almacenar las solicitudes
solicitudes = []

# Abrir y leer el archivo CSV
with open("solicitudes.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)

    # Recorrer los registros del archivo
    for fila in lector:

        # Guardar cada diccionario dentro de la lista
        solicitudes.append(fila)

        # Mostrar todas las columnas de cada solicitud
        print(
            fila["id_registro"], "|",
            fila["actividad"], "|",
            fila["area"], "|",
            fila["categoria"], "|",
            fila["prioridad"], "|",
            fila["estado"], "|",
            fila["dias_gestion"], "|",
            fila["horas_dedicadas"], "|",
            fila["requiere_seguimiento"]
        )
