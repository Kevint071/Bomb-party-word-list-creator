import threading
from config.settings import Settings
from core.captura.capturador import CapturadorDePantalla
from core.captura.stop_signal import StopSignal
from core.ocr.ocr_handler import OcrHandler
from core.utils import Utilidades
from queue import Queue, Empty

class Pipeline:
    def __init__(self):
        self.settings = Settings()
        self.utilidades = Utilidades()
        self.utilidades.seleccionar_carpeta()
        self.ocr_handler = OcrHandler()
        self.capture_queue = Queue()
        self.stop_signal = StopSignal()
        self.capturador = CapturadorDePantalla(capture_queue=self.capture_queue, stop_signal=self.stop_signal)

    def run(self):
        try:
            capture_thread = threading.Thread(target=self.capturador.iniciar_captura, daemon=True)
            capture_thread.start()

            while True:
                try:
                    image_path = self.capture_queue.get(timeout=0.1)
                    print(f"📸 Procesando captura: {image_path}")

                    if (texto := self.ocr_handler.extraer_texto(image_path)) == "":
                        print(f"❌ No se detectó texto en la imagen seleccionada.\n")
                        self.capture_queue.task_done()
                        continue

                    print(f"📄 Resultado OCR: {texto}\n")

                    self.capture_queue.task_done()

                except Empty:
                    if not self.capturador.running or self.stop_signal.is_stopped():
                        break
                    continue

        except KeyboardInterrupt:
            print("\n🛑 Interrupción provocada por el usuario.")
            self.capturador.detener_capturas()
            print("✅ Programa terminado.")
        except Exception as e:
            print(f"⚠️ Ocurrió un error: {e}")
            self.capturador.detener_capturas()
        finally:
            self.capturador.detener_capturas()