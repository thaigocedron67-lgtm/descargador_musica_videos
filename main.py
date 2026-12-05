from modules.descargador import descargar_contenido, mostrar_historial


def mostrar_menu():
    print("\n=== DESCARGADOR DE MÚSICA Y VIDEO ===")
    print("1. Descargar por enlace (URL)")
    print("2. Buscar por nombre y descargar")
    print("3. Ver historial de descargas")
    print("4. Salir")


def elegir_tipo_descarga():
    while True:
        print("\n¿Qué deseas descargar?")
        print("1. Canción (audio)")
        print("2. Video")
        eleccion = input("Elige una opción (1-2): ").strip()

        if eleccion == "1":
            return "audio"
        elif eleccion == "2":
            return "video"
        else:
            print("Opción no válida. Elige 1 o 2.")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-4): ").strip()

        if opcion == "1":
            url = input("Pega el enlace del video: ").strip()
            if url:
                tipo = elegir_tipo_descarga()
                descargar_contenido(url, es_busqueda=False, tipo=tipo)
            else:
                print("El enlace no puede estar vacío.")

        elif opcion == "2":
            busqueda = input("Escribe el nombre de la canción o video y el canal: ").strip()
            if busqueda:
                tipo = elegir_tipo_descarga()
                descargar_contenido(busqueda, es_busqueda=True, tipo=tipo)
            else:
                print("Debes escribir un término de búsqueda.")

        elif opcion == "3":
            mostrar_historial()

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()