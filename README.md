# Bomb Party Word List Creator

## Descripción

Bomb Party Word List Creator es un proyecto educativo diseñado para jugadores del juego en línea Bomb Party (jklm.fun). Esta herramienta permite a los usuarios capturar manualmente palabras de la interfaz del juego mediante selecciones de pantalla con el ratón, extraer el texto usando OCR (Optical Character Recognition), y gestionar una lista personal de palabras.

El programa verifica si la palabra extraída ya existe en una lista predefinida o nueva, añadiéndola solo si es única. Es ideal para jugadores que desean registrar palabras vistas en el juego para análisis personal o práctica, sin automatizar el juego ni interactuar con los servidores de JKLM.

Implementado en Python, el código utiliza una arquitectura modular con clases que separan las responsabilidades de captura de pantalla, manejo de eventos, validación de áreas, y procesamiento de imágenes. La captura es completamente manual, guiada por el usuario, y el programa se puede detener con **Esc**.

> **Nota Importante**: Este proyecto es un experimento educativo para aprender sobre OCR y procesamiento de imágenes. No está diseñado para automatizar Bomb Party, compartir listas de palabras, ni violar los Términos de Servicio de jklm.fun. Los usuarios deben usarlo de manera responsable y respetando las reglas del juego.

## Advertencia Legal

Este software se proporciona únicamente con fines educativos y de uso personal. El autor no distribuye listas de palabras ni fomenta su distribución, en cumplimiento con la política de jklm.fun que prohíbe compartir diccionarios del juego. El autor no se hace responsable por el uso indebido de esta herramienta, incluyendo, pero no limitado a, la automatización del juego, la creación de listas de palabras compartidas, o cualquier violación de los Términos de Servicio de jklm.fun.

Los usuarios son responsables de asegurarse de que su uso cumpla con las políticas de JKLM y las leyes aplicables. No utilice esta herramienta para actividades que infrinjan los derechos de autor, las reglas del juego, o las normativas de protección de datos. Si tiene dudas sobre la compatibilidad de este programa con las reglas de Bomb Party, contacte al equipo de JKLM a través de su Discord oficial antes de usarlo.

## Características

- **Captura manual interactiva**: Permite seleccionar un área de la pantalla con el mouse para capturar palabras del juego Bomb Party.
- **Extracción de texto con OCR**: Procesa imágenes para extraer palabras en MAYÚSCULAS, sin caracteres especiales como la "ñ" ni tildes, respetando las reglas del juego.
- **Gestión de listas personales**: Añade palabras únicas a una lista local, evitando duplicados automáticamente.
- **Validación de área**: Asegura que las capturas tengan un tamaño mínimo (10x10 píxeles) para evitar errores en el procesamiento.
- **Interfaz en consola**: Proporciona mensajes claros sobre selección, captura y guardado de palabras.
- **Cancelación segura**: Permite detener el programa en cualquier momento utilizando la combinación de teclas **Esc**.
- **Código modular**: Organizado en clases independientes para facilitar el mantenimiento, la comprensión y el aprendizaje del código.

## Requisitos

### Software

- Python 3.8+

### Dependencias

Las siguientes bibliotecas de Python son necesarias. Puedes instalarlas con pip:

    pip install pynput mss keyboard pillow tesseract

- **pynput**: Para capturar eventos del ratón y teclado.
- **mss**: Para realizar capturas de pantalla de alta velocidad.
- **keyboard**: Para detectar la combinación **Esc**.
- **pillow**: Para procesamiento de imágenes.
- **pytesseract**: Para extracción de texto mediante OCR.

## Uso

- Inicia el programa con python main.py.
- Haz clic y arrastra el ratón para seleccionar un área de la pantalla que contenga una palabra de Bomb Party.
- El programa extrae la palabra usando OCR y la valida (mayúsculas, sin ñ ni tildes, una sola palabra).
- Si la palabra es única, se añade a tu lista local.
- Repite o presiona **Esc** para salir.

> Advertencia: No captures información personal (como nombres de usuarios o chats) para evitar violar leyes de protección de datos. Mantén las listas generadas privadas y no las compartas, conforme a las políticas de jklm.fun.

## Contribuciones

¡Las contribuciones son bienvenidas! Si deseas mejorar el código, abre un issue o envía un pull request. Por favor, respeta las políticas de jklm.fun y no añadas funcionalidades que automaticen el juego o distribuyan listas de palabras.

## Licencia

Este proyecto está licenciado bajo la Licencia MIT (LICENSE). Úsalo bajo tu propio riesgo y asegúrate de cumplir con los Términos de Servicio de jklm.fun. El autor no se responsabiliza por el mal uso de este software.
