# Bomb Party Word List Creator

## Descripción

Bomb Party Word List Creator es una herramienta diseñada para jugadores del juego en línea Bomb Party disponible en **jklm.fun**. Este proyecto permite capturar palabras específicas de la pantalla mediante una selección de área con el ratón, extraer el texto de la captura utilizando tecnología OCR (Optical Character Recognition), y gestionar una lista de palabras.

La herramienta verifica si la palabra extraída ya existe en una lista predefinida o creada desde cero, agregándola si no está presente. Es ideal para jugadores que desean mantener un registro de palabras utilizadas en el juego o analizarlas posteriormente.
El programa está implementado en Python y utiliza una arquitectura modular con varias clases que separan las responsabilidades de captura de pantalla, manejo de eventos, validación de áreas, y procesamiento de imágenes. La captura de pantalla se realiza de forma interactiva, permitiendo al usuario seleccionar un área con el ratón y detener el programa con la combinación Ctrl+C.

## Características

-   **Captura de pantalla interactiva**: Selecciona un área de la pantalla con el ratón para capturar palabras de Bomb Party.
-   **Extracción de texto con OCR**: Utiliza tecnología OCR para extraer palabras de las imágenes capturadas.
-   **Gestión de lista de palabras**: Compara palabras extraídas con una lista existente o crea una nueva, añadiendo palabras únicas.
-   **Validación de área**: Asegura que el área seleccionada cumpla con un tamaño mínimo (10x10 píxeles) para evitar capturas inválidas.
-   **Interfaz de usuario en consola**: Proporciona retroalimentación clara sobre las acciones realizadas (selección, captura, guardado, etc.).
-   **Cancelación segura**: Permite detener el programa en cualquier momento con Ctrl+C.
-   **Modularidad**: Código organizado en clases independientes para facilitar mantenimiento y escalabilidad.

## Requisitos

### Software

-   Python 3.8+

### Dependencias

Las siguientes bibliotecas de Python son necesarias. Puedes instalarlas con pip:

    pip install pynput mss keyboard pillow tesseract

-   **pynput**: Para capturar eventos del ratón y teclado.
-   **mss**: Para realizar capturas de pantalla de alta velocidad.
-   **keyboard**: Para detectar la combinación Ctrl+C.
-   **pillow**: Para procesamiento de imágenes.
-   **pytesseract**: Para extracción de texto mediante OCR.
