# Gestor de solicitudes administrativas

Proyecto Integrador Final de Python y Análisis de Datos, UNIMINUTO.

## Propósito

El programa permite consultar y analizar las solicitudes internas de Distribuciones Andina S.A.S., una empresa ficticia. Lee los datos desde un archivo CSV y presenta los resultados en un menú de consola. Los datos del proyecto son simulados.

## Archivos del proyecto

| Archivo | Contenido |
| --- | --- |
| `main.py` | Programa principal. Lee el CSV, muestra el menú, consulta solicitudes y genera el resumen y el gráfico. |
| `solicitudes.csv` | Datos de las solicitudes. Debe estar en la misma carpeta que `main.py`. |
| `README.md` | Propósito del proyecto e instrucciones para ejecutarlo. |

## Cómo ejecutar el programa completo

1. Abre la carpeta `proyecto_final` en Visual Studio Code con **Archivo → Abrir carpeta**. Verifica que `main.py` y `solicitudes.csv` estén en la misma carpeta.
2. Abre **Terminal → Nueva terminal** en VS Code. Los comandos siguientes se escriben en la terminal, no dentro de `main.py`.
3. Si todavía no tienes Matplotlib instalado, ejecuta el comando de instalación de tu sistema. Matplotlib es la biblioteca que se usa para dibujar el gráfico del resumen. Se instala una vez por entorno de Python; este comando no inicia el programa.

   **Mac:**

   ```bash
   python3 -m pip install matplotlib
   ```

   **Windows:**

   ```powershell
   py -m pip install matplotlib
   ```

4. Para ejecutar **todo el programa**, escribe el comando de tu sistema y presiona **Enter**:

   **Mac:**

   ```bash
   python3 main.py
   ```

   **Windows:**

   ```powershell
   py main.py
   ```

   Si en Windows no funciona `py`, usa `python` en ambos comandos. Usa el mismo intérprete para instalar Matplotlib y ejecutar `main.py`.

5. El programa lee `solicitudes.csv`, prepara los datos y muestra el menú. Cuando aparezca **`Elige una opción (1 a 4):`**, escribe un número y presiona **Enter**. El gráfico solo se abre al elegir **`1. Ver resumen`**. Para cerrar el programa normalmente, elige **`4. Salir`**.

## Cómo usar el menú

Escribe el número de la opción en la terminal y presiona **Enter**.

1. **Ver resumen:** muestra cantidades y porcentajes por estado, media y mediana de los días de gestión, categorías únicas, conclusiones y un gráfico de barras. Cierra la ventana del gráfico para volver al menú.
2. **Consultar solicitud por ID:** escribe un código como `ADM003` para ver el detalle.
3. **Listar solicitudes que requieren seguimiento:** muestra las solicitudes marcadas para seguimiento.
4. **Salir:** finaliza el programa.