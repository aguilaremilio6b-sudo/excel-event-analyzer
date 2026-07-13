print("Excel Event Analyzer v1.1")
import os
import pandas as pd


def buscar_archivo_excel():
    """Busca el primer archivo .xls o .xlsx de la carpeta."""

    for nombre in os.listdir():
        if nombre.endswith((".xls", ".xlsx")):
            return nombre

    return None


def cargar_datos(archivo):
    """Lee el archivo Excel y devuelve un DataFrame."""

    try:
        datos = pd.read_excel(archivo)
        return datos

    except Exception as error:
        print("\n❌ No fue posible leer el archivo.")
        print("Detalle del error:", error)
        return None


def mostrar_informacion_general(datos):
    """Muestra un resumen general del archivo."""

    print("\n" + "=" * 45)
    print("INFORMACIÓN GENERAL")
    print("=" * 45)

    print("Número de eventos:", len(datos))
    print("Número de columnas:", len(datos.columns))

    if "Caso" in datos.columns:
        print("Casos únicos:", datos["Caso"].nunique())

    if "Actividad" in datos.columns:
        print("Actividades diferentes:", datos["Actividad"].nunique())

    if "Departamento" in datos.columns:
        print("Departamentos:", datos["Departamento"].nunique())

    if "Fecha" in datos.columns:
        fechas = pd.to_datetime(datos["Fecha"], errors="coerce")

        print("Fecha inicial:", fechas.min())
        print("Fecha final:", fechas.max())

    print("\nColumnas encontradas:")

    for columna in datos.columns:
        print("-", columna)


def mostrar_actividades(datos):
    """Muestra las actividades y su frecuencia."""

    print("\n" + "=" * 45)
    print("FRECUENCIA DE ACTIVIDADES")
    print("=" * 45)

    if "Actividad" not in datos.columns:
        print("❌ No existe una columna llamada 'Actividad'.")
        return

    frecuencia = datos["Actividad"].value_counts()

    print(frecuencia)


def mostrar_departamentos(datos):
    """Muestra los departamentos y su frecuencia."""

    print("\n" + "=" * 45)
    print("EVENTOS POR DEPARTAMENTO")
    print("=" * 45)

    if "Departamento" not in datos.columns:
        print("❌ No existe una columna llamada 'Departamento'.")
        return

    frecuencia = datos["Departamento"].value_counts()

    print(frecuencia)


def buscar_caso(datos):
    """Busca todos los eventos asociados con un caso."""

    if "Caso" not in datos.columns:
        print("❌ No existe una columna llamada 'Caso'.")
        return

    print("\nCasos disponibles:")
    print(datos["Caso"].drop_duplicates().tolist())

    caso_buscado = input("\nEscribe el número del caso: ")

    casos_como_texto = datos["Caso"].astype(str)

    resultado = datos[casos_como_texto == caso_buscado]

    if resultado.empty:
        print("\n❌ No se encontró ese caso.")
    else:
        if "Fecha" in resultado.columns:
            resultado = resultado.sort_values("Fecha")

        print("\nEventos encontrados:")
        print(resultado.to_string(index=False))


def mostrar_eventos_por_caso(datos):
    """Cuenta cuántos eventos tiene cada caso."""

    print("\n" + "=" * 45)
    print("EVENTOS POR CASO")
    print("=" * 45)

    if "Caso" not in datos.columns:
        print("❌ No existe una columna llamada 'Caso'.")
        return

    eventos_por_caso = datos.groupby("Caso").size()

    print(eventos_por_caso)


def mostrar_menu():
    """Muestra las opciones disponibles."""

    print("\n" + "=" * 45)
    print("ANALIZADOR DE EVENT LOG")
    print("=" * 45)

    print("1. Ver información general")
    print("2. Ver frecuencia de actividades")
    print("3. Ver eventos por departamento")
    print("4. Buscar un caso")
    print("5. Ver cantidad de eventos por caso")
    print("6. Mostrar las primeras filas")
    print("0. Salir")


def ejecutar_programa():
    """Función principal del programa."""

    archivo = buscar_archivo_excel()

    if archivo is None:
        print("❌ No se encontró ningún archivo Excel.")
        return

    print("📄 Archivo encontrado:", archivo)

    datos = cargar_datos(archivo)

    if datos is None:
        return

    print("✅ Archivo leído correctamente.")

    while True:
        mostrar_menu()

        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            mostrar_informacion_general(datos)

        elif opcion == "2":
            mostrar_actividades(datos)

        elif opcion == "3":
            mostrar_departamentos(datos)

        elif opcion == "4":
            buscar_caso(datos)

        elif opcion == "5":
            mostrar_eventos_por_caso(datos)

        elif opcion == "6":
            print("\nPrimeras cinco filas:")
            print(datos.head())

        elif opcion == "0":
            print("\nPrograma finalizado.")
            break

        else:
            print("\n❌ Opción no válida. Intenta nuevamente.")


ejecutar_programa()