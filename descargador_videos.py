import os
from yt_dlp import YoutubeDL

carpeta = "peliculas"
os.makedirs(carpeta, exist_ok=True)

# Videos libres de derechos (funcionales y estables)
links = [
    "https://www.youtube.com/watch?v=2OEL4P1Rz04",  # Bensound - Energy (royalty free)
    "https://www.youtube.com/watch?v=8Q0YQF7bM0s",  # AudioJungle - Inspiring Cinematic
    "https://www.youtube.com/watch?v=Vt7H9-TcJ5Q",  # Scott Buckley - Titan (Creative Commons)
    "https://www.youtube.com/watch?v=jK2aIUmmdP4",  # Keys of Moon - The Epic Hero
    "https://www.youtube.com/watch?v=Y1_VsyLAGuk"   # AShamaluevMusic - Epic Motivation
]

# Configuración para descargar correctamente video + audio
opciones = {
    "format": "bestvideo+bestaudio/best",
    "merge_output_format": "mp4",
    "outtmpl": os.path.join(carpeta, "pelicula%(autonumber)03d.%(ext)s"),
    "noplaylist": True,
    "quiet": False,
}

ydl = YoutubeDL(opciones)

for url in links:
    try:
        print(f"Descargando: {url}")
        ydl.download([url])
        print("Descargado correctamente.\n")
    except Exception as e:
        print(f"Error con {url}: {e}\n")

print("Descarga completada.")
