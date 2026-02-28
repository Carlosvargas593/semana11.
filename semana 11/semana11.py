import os


def limpiar_pantalla():
    # Limpia la consola para mantener el orden (Windows o Linux/Mac)
    os.system('cls' if os.name == 'nt' else 'clear')


# 1. Diccionario con las palabras base (Español: Inglés)
# Usamos el español como llave para facilitar la traducción de frases en español
diccionario = {
    "tiempo": "time",
    "persona": "person",
    "año": "year",
    "camino": "way",
    "día": "day",
    "cosa": "thing",
    "hombre": "man",
    "mundo": "world",
    "vida": "life",
    "mano": "hand",
    "parte": "part",
    "niño": "child",
    "niña": "child",
    "ojo": "eye",
    "mujer": "woman",
    "lugar": "place",
    "trabajo": "work",
    "semana": "week",
    "caso": "case",
    "punto": "point",
    "gobierno": "government",
    "empresa": "company"
}


def traducir_frase():
    print("\n--- TRADUCIR FRASE ---")
    frase = input("Ingrese la frase en español: ")

    # Separamos la frase en palabras
    palabras = frase.split()
    resultado = []

    for palabra in palabras:
        # Quitamos signos de puntuación para no fallar en la búsqueda
        limpia = palabra.strip(",.!?¡¿").lower()

        # Si la palabra está en el diccionario, la traducimos
        if limpia in diccionario:
            traduccion = diccionario[limpia]
            # Mantenemos la puntuación original reemplazando solo el texto
            palabra_traducida = palabra.lower().replace(limpia, traduccion)
            resultado.append(palabra_traducida)
        else:
            # Si no está, se mantiene la original
            resultado.append(palabra)

    print("\nTraducción parcial:")
    print(" ".join(resultado))
    input("\nPresione Enter para continuar...")


def agregar_palabra():
    print("\n--- AGREGAR PALABRAS ---")
    espanol = input("Palabra en Español: ").strip().lower()
    ingles = input("Traducción en Inglés: ").strip().lower()

    if espanol not in diccionario:
        diccionario[espanol] = ingles
        print(f"¡Éxito! '{espanol}' ha sido agregada como '{ingles}'.")
    else:
        print("Esta palabra ya existe en el diccionario.")
    input("\nPresione Enter para continuar...")


def mostrar_menu():
    while True:
        limpiar_pantalla()
        print("==================== MENÚ ====================")
        print("1. Traducir una frase")
        print("2. Agregar palabras al diccionario")
        print("0. Salir")
        print("==============================================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            traducir_frase()
        elif opcion == "2":
            agregar_palabra()
        elif opcion == "0":
            print("Saliendo del programa... ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")
            input("Presione Enter...")


if __name__ == "__main__":
    mostrar_menu()