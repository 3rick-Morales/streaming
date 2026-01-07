import os
import base64
import Pyro4

@Pyro4.expose

class ServidorStreaming:
    def __init__(self, carpeta="peliculas"):
        self.carpeta = carpeta

    def listar_videos(self):
        """Devuelve la lista de videos disponibles."""
        return sorted([v for v in os.listdir(self.carpeta) if v.endswith(".mp4")])

    def leer_video(self, nombre_video):
        """Lee y devuelve el contenido binario del video en base64."""
        ruta = os.path.join(self.carpeta, nombre_video)
        if not os.path.exists(ruta):
            return None

        with open(ruta, "rb") as f:
            datos = f.read()

        # Codificamos los bytes a base64 para enviarlos como texto seguro
        return base64.b64encode(datos).decode("utf-8")


def main():
    servidor = ServidorStreaming()

    # 🔧 Usa tu IP real en la red (ajústala si cambia)
    daemon = Pyro4.Daemon(host="172.17.44.163")
    ns = Pyro4.locateNS(host="172.17.44.163")

    uri = daemon.register(servidor)
    ns.register("ServidorStreaming", uri)

    print("Servidor de Streaming activo en 172.17.44.163 y registrado como 'ServidorStreaming'")
    daemon.requestLoop()


if __name__ == "__main__":
    main()
