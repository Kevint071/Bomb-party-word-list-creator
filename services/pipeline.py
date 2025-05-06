from core.captura.capturador import CapturadorDePantalla


class Pipeline:
    def __init__(self):
        self.capturador = CapturadorDePantalla()

    def run(self):
        try:
            self.capturador.iniciar_captura()
        except KeyboardInterrupt:
            print("\n🛑 Interrupción provocada por el usuario.")
            print("✅ Programa terminado.")
        except Exception as e:
            print(f"⚠️ Ocurrió un error: {e}")
