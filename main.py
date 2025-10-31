from artista import Cantante, DJ, Banda, iniciar_festival

def main():
    lista_artistas = []

    try:
        cantidad = int(input(" ¿Cuántos artistas se presentarán en el festival? "))
    except ValueError:
        print("Introduce un número válido.")
        return

    for i in range(cantidad):
        print(f"\n--- Registro del artista {i+1} ---")
        tipo = input("Tipo de artista (Cantante / DJ / Banda): ").strip().lower()
        nombre = input("Nombre del artista: ").strip()
        genero = input("Género musical: ").strip()
        try:
            popularidad = int(input("Popularidad (1-100): ").strip())
        except ValueError:
            print("Popularidad inválida, se pondrá 50 por defecto.")
            popularidad = 50

        if tipo == "cantante":
            cancion = input("Canción más popular: ").strip()
            artista = Cantante(nombre, genero, popularidad, cancion)

        elif tipo == "dj":
            estilo = input("Estilo del DJ: ").strip()
            artista = DJ(nombre, genero, popularidad, estilo)

        elif tipo == "banda":
            try:
                integrantes = int(input("Número de integrantes: ").strip())
            except ValueError:
                integrantes = 4
            artista = Banda(nombre, genero, popularidad, integrantes)

        else:
            print(" Tipo de artista no válido. Intenta nuevamente.")
            continue

        lista_artistas.append(artista)

    if lista_artistas:
        iniciar_festival(lista_artistas)
    else:
        print("No hay artistas registrados. Saliendo.")

if __name__ == "__main__":
    main()
