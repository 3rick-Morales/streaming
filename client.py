import Pyro4
import base64
import tempfile
import subprocess
import os

NS_HOST = "172.17.44.163"  # ajusta si cambia la IP del servidor

def abrir_con_ffplay(ruta):
    """Lanza ffplay en un proceso independiente (no bloqueante)."""
    try:
        # -autoexit : salir al terminar, -nodisp evita ventana (si quieres ventana, quitar -nodisp)
        # aquí dejamos la ventana (sin -nodisp) y salida automática cuando termine.
        subprocess.Popen(
            ["ffplay", "-autoexit", ruta],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return True
    except FileNotFoundError:
        return False

def reproducir_video_local(datos_base64, nombre_video):
    """Decodifica base64, guarda en archivo temporal y lo abre con ffplay (o xdg-open si no hay ffplay)."""
    try:
        datos = base64.b64decode(datos_base64)

        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
            tmp.write(datos)
            ruta_temp = tmp.name

        print(f"Reproduciendo {nombre_video} ...")

        if not abrir_con_ffplay(ruta_temp):
            # fallback a xdg-open si ffplay no está instalado
            print("ffplay no encontrado; abriendo con xdg-open en su lugar.")
            subprocess.Popen(
                ["xdg-open", ruta_temp],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

    except Exception as e:
        print(f"Error reproduciendo el video: {e}")


def main():
    try:
        ns = Pyro4.locateNS(host=NS_HOST)
        uri = ns.lookup("ServidorStreaming")
        servidor = Pyro4.Proxy(uri)

    except Exception as e:
        print(f"No se pudo conectar con el NameServer en {NS_HOST}: {e}")
        return

    while True:
        try:
            videos = servidor.listar_videos()
        except Exception as e:
            print(f"Error al obtener la lista de videos: {e}")
            return

        if not videos:
            print("No hay videos disponibles en el servidor.")
            return

        print("\n=== MENÚ DE VIDEOS DISPONIBLES ===")
        for i, v in enumerate(videos, 1):
            print(f"{i}. {v}")
        print("0. Salir\n")

        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("Saliendo del cliente...")
            break

        try:
            idx = int(opcion) - 1
            if 0 <= idx < len(videos):
                nombre_video = videos[idx]
                print(f"\nSolicitando {nombre_video} al servidor...")
                datos = servidor.leer_video(nombre_video)  # espera base64 string
                if datos is None:
                    print("El video no existe o no se pudo leer en el servidor.")
                    continue
                reproducir_video_local(datos, nombre_video)
            else:
                print("Opción inválida, elija un número de la lista.")
        except ValueError:
            print("Ingrese un número válido.")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
