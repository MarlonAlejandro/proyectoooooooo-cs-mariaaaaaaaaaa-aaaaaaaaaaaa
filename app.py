import json
import os
from datetime import datetime, timedelta

FORMATO_FECHA = "%Y-%m-%d %H:%M"
RUTA_ARCHIVO = os.path.join(os.path.dirname(__file__), "citas_peluqueria.json")
citas = []

COLORES_ARCOIRIS = [
    "\033[91m",
    "\033[93m",
    "\033[92m",
    "\033[96m",
    "\033[94m",
    "\033[95m"
]
RESET = "\033[0m"

def imprimir_arcoiris(texto):
    resultado = ""
    indice = 0
    for caracter in texto:
        if caracter == "\n":
            resultado += "\n"
        else:
            resultado += COLORES_ARCOIRIS[indice % len(COLORES_ARCOIRIS)] + caracter
            indice += 1
    resultado += RESET
    print(resultado)

def convertir_fecha(texto):
    return datetime.strptime(texto, FORMATO_FECHA)

def agregar_cita():
    cliente = input("Nombre del cliente: ")
    inicio = convertir_fecha(input("Hora de inicio (YYYY-MM-DD HH:MM): "))
    fin = convertir_fecha(input("Hora de fin (YYYY-MM-DD HH:MM): "))
    servicios = input("Servicios (corte, tinte, barba, etc): ").split(",")

    citas.append({
        "cliente": cliente,
        "inicio": inicio,
        "fin": fin,
        "servicios": servicios
    })

    print("Cita registrada correctamente.")

def listar_citas():
    if not citas:
        print("No hay citas registradas.")
        return

    for c in citas:
        print(
            c["cliente"],
            "|",
            c["inicio"].strftime(FORMATO_FECHA),
            "-",
            c["fin"].strftime(FORMATO_FECHA),
            "|",
            ", ".join(c["servicios"])
        )

def existe_conflicto(candidato):
    for c in citas:
        if candidato["inicio"] < c["fin"] and candidato["fin"] > c["inicio"]:
            return True
    return False

def buscar_horario_disponible():
    hora_inicial = convertir_fecha(input("Hora inicial (YYYY-MM-DD HH:MM): "))
    duracion = int(input("Duración en minutos: "))
    paso = timedelta(minutes=15)

    tiempo = hora_inicial
    duracion_total = timedelta(minutes=duracion)

    for _ in range(200):
        candidato = {
            "inicio": tiempo,
            "fin": tiempo + duracion_total
        }

        if not existe_conflicto(candidato):
            print("Horario disponible:")
            print(
                tiempo.strftime(FORMATO_FECHA),
                "a",
                (tiempo + duracion_total).strftime(FORMATO_FECHA)
            )
            return

        tiempo += paso

    print("No se encontró un horario disponible.")

def guardar_datos():
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(
            [
                {
                    "cliente": c["cliente"],
                    "inicio": c["inicio"].strftime(FORMATO_FECHA),
                    "fin": c["fin"].strftime(FORMATO_FECHA),
                    "servicios": c["servicios"]
                }
                for c in citas
            ],
            archivo,
            indent=2,
            ensure_ascii=False
        )

    print("Datos guardados.")

def cargar_datos():
    global citas

    if not os.path.exists(RUTA_ARCHIVO):
        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump([], archivo)
        citas = []
        return

    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    citas = [
        {
            "cliente": c["cliente"],
            "inicio": convertir_fecha(c["inicio"]),
            "fin": convertir_fecha(c["fin"]),
            "servicios": c["servicios"]
        }
        for c in datos
    ]

    print("Datos cargados.")

def menu():
    cargar_datos()

    while True:
        print("\n--- PELUQUERÍA ---")
        print("1. Registrar cita")
        print("2. Ver citas")
        print("3. Buscar horario disponible")
        print("4. Guardar")
        print("5. Salir")
        print("-1. easter egg ;)")

        opcion = input("> ")

        if opcion == "1":
            agregar_cita()
        elif opcion == "2":
            listar_citas()
        elif opcion == "3":
            buscar_horario_disponible()
        elif opcion == "4":
            guardar_datos()
        elif opcion == "5":
            guardar_datos()
            break
        elif opcion == "-1":
            imprimir_arcoiris(
                "Los pulpos tienen tres corazones y sangre azul.\n"
                "Dos corazones bombean sangre a las branquias y el tercero al resto del cuerpo,\n"
                "pero cuando nadan ese tercer corazón se detiene,\n"
                "por eso prefieren desplazarse arrastrándose en lugar de nadar.\n\n"
                "Mi novio es un crack :)\n"
            )
        else:
            print("Opción no válida. >:(")

menu()