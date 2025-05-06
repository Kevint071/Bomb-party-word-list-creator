from config.settings import Settings
from core.captura.capturador import CapturadorDePantalla
from core.utils import Utilidades


class Pipeline:
    def __init__(self):
        self.settings = Settings()
        self.utilidades = Utilidades()
        self.utilidades.seleccionar_carpeta()

        self.capturador = CapturadorDePantalla()

    def run(self):
        try:
            self.capturador.iniciar_captura()
        except KeyboardInterrupt:
            print("\n🛑 Interrupción provocada por el usuario.")
            print("✅ Programa terminado.")
        except Exception as e:
            print(f"⚠️ Ocurrió un error: {e}")
