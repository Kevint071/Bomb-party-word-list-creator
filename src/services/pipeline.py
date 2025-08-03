import threading
from queue import Empty
from core.storage.storage import Storage
from core.utils import FolderSelector, TerminalUI, PathValidator
from core.text_recognition.ocr import OCR
from config import QueueManager, SignalManager
from core.captura.capturador import CapturadorDePantalla
from core.text_recognition.text_detector import TextDetector


class Pipeline:
    def __init__(self):
        self.validacion_rutas()
        self.seleccion_carpetas()
        self.ocr = OCR()
        self.storage = Storage()
        self.terminal_ui = TerminalUI()
        self.text_detector = TextDetector()
        self.capturador = CapturadorDePantalla()
        self.captures_signal = SignalManager("captures")
        self.capture_queue = QueueManager("captures").queue

    def run(self):
        try:
            self.iniciar_captura_en_hilo()

            while True:
                try:
                    image_path = self.capture_queue.get(timeout=0.1)
                    self.procesar_captura(image_path)
                    self.capture_queue.task_done()
                except Empty:
                    if not self.capturador.running or not self.captures_signal.is_alive:
                        break
                    continue
        
            
            self.capturador.detener_capturas()

        except KeyboardInterrupt:
            print("⛔ Interrupción provocada por el usuario.")
            self.capturador.detener_capturas()
            print("🚩 Programa terminado.")
        except Exception as e:
            print(f"⚠️ Ocurrió un error: {e}")
            self.capturador.detener_capturas()
        finally:
            self.capturador.detener_capturas()

    def iniciar_captura_en_hilo(self):
        capture_thread = threading.Thread(
            target=self.capturador.iniciar_captura, daemon=True)
        capture_thread.start()

    def procesar_captura(self, image_path: str) -> None:
        print("\n  🔍 Detectando palabras...")
        detections = self.text_detector.detect(image_path)
        if detections.size == 0:
            print("  💥 No se detectaron palabras de JKLM ♊\n")
            return

        extracted_texts: set = set()
        print(f"  🍀 Posibles palabras detectadas: {len(detections)}\n")

        for i, detection in enumerate(detections):
            self.terminal_ui.print_horizontal_line()
            print(f"  🎲 Probabilidad de palabra {i+1}: {(detection[4] * 100):.2f}%")
            result = self.ocr.extraer_texto(image_path, detection)
            if not len(result):
                print("❌ No se detectó texto en la imagen seleccionada.\n")
                continue
            extracted_texts.add(result)

            format_result = result[0] if len(result) == 1 else result 
            print(f"  🎯 RESULTADO FINAL: {format_result}")

        self.terminal_ui.print_horizontal_line()
        print(f"  📋 Textos extraidos: {extracted_texts}")

    @staticmethod
    def seleccion_carpetas() -> None:
        """Selecciona las carpetas para guardar imágenes y lista de palabras."""
        while True:
            use_default_dirs: str = input(
                "🔎 ¿Usar carpetas por defecto? (s/n): ").strip().lower()
            if use_default_dirs == "s":
                print("\n📂 Usando carpetas por defecto.")
                break
            elif use_default_dirs == "n":
                print("\n🔍 Seleccionando carpetas...")
                folder_selector = FolderSelector()
                folder_selector.select_folder("images")
                folder_selector.select_folder("word_list")
                break
            else:
                print("❌ Opción no válida. Por favor, elige 's' o 'n'.\n")
    
    def validacion_rutas(self):
        validator = PathValidator()
        validacion = validator.validate_paths()

        if not validacion:
            print("❌ Error en la validación de rutas. Por favor, revisa las configuraciones.")
            exit(1)

        print("✅ Rutas de configuración validadas correctamente.")