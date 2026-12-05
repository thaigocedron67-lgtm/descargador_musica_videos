from datetime import datetime
import os
import yt_dlp
import static_ffmpeg

static_ffmpeg.add_paths()


def preparar_carpeta(nombre_carpeta="descargas"):
    """Crea y devuelve siempre la carpeta de descargas dentro de la raíz del proyecto."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ruta_destino = os.path.join(base_dir, nombre_carpeta)
    os.makedirs(ruta_destino, exist_ok=True)
    return ruta_destino


def obtener_ruta_historial(nombre_archivo="historial_descargas.txt"):
    """Devuelve la ruta del archivo de historial en la raíz del proyecto."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, nombre_archivo)


def leer_historial():
    """Lee las líneas guardadas en el archivo de historial y las devuelve en una lista."""
    ruta_historial = obtener_ruta_historial()
    if not os.path.exists(ruta_historial):
        return []

    with open(ruta_historial, "r", encoding="utf-8") as archivo:
        return [linea.strip() for linea in archivo.readlines() if linea.strip()]


def escribir_historial(titulo, origen, tipo_formato, carpeta):
    """Escribe una nueva descarga al final del archivo de historial."""
    ruta_historial = obtener_ruta_historial()
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    registro = f"{fecha_hora} | {origen} | {tipo_formato} | {titulo} | {carpeta}\n"

    with open(ruta_historial, "a", encoding="utf-8") as archivo:
        archivo.write(registro)


def mostrar_historial():
    """Muestra en pantalla el historial leído desde el archivo."""
    registros = leer_historial()

    if not registros:
        print("\nNo hay descargas registradas todavía.")
        return

    print("\n=== HISTORIAL DE DESCARGAS ===")
    for i, linea in enumerate(registros, start=1):
        print(f"{i}. {linea}")


def descargar_contenido(entrada, es_busqueda=False, tipo="audio"):
    """
    Descarga audio en MP3 o video desde una URL o búsqueda,
    y registra la operación en el historial.
    """
    carpeta = preparar_carpeta()
    consulta = f"ytsearch1:{entrada}" if es_busqueda else entrada
    origen = "Búsqueda" if es_busqueda else "Enlace"

    if tipo == "video":
        formato = "bestvideo+bestaudio/best"
        etiqueta_tipo = "Video"
        postprocesadores = []
    else:
        formato = "bestaudio/best"
        etiqueta_tipo = "Canción (MP3)"
        postprocesadores = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ]

    opciones = {
        "format": formato,
        "outtmpl": os.path.join(carpeta, "%(title)s.%(ext)s"),
        "extractor_args": {"youtube": {"player_client": ["web", "android"]}},
        "postprocessors": postprocesadores,
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
    }

    try:
        print(f"\nProcesando {etiqueta_tipo.lower()}, por favor espere...")
        with yt_dlp.YoutubeDL(opciones) as ydl:
            info = ydl.extract_info(consulta, download=True)

            if es_busqueda and "entries" in info and info["entries"]:
                titulo = info["entries"][0].get("title", "Desconocido")
            else:
                titulo = info.get("title", "Desconocido")

        escribir_historial(titulo, origen, etiqueta_tipo, carpeta)
        print(f"¡Descarga completada ({etiqueta_tipo})! Guardado en: {carpeta} ({titulo})")

    except Exception as e:
        print(f"Ocurrió un error al intentar descargar: {e}")