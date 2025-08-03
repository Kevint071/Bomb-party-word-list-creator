import re


class TextValidator:
    """Clase para validar texto extraído."""

    @staticmethod
    def contains_text(text: str) -> bool:
        """Valida si el texto es significativo (no vacío ni solo espacios)."""

        return text.strip() != "" and not text.isspace()

    @staticmethod
    def extract_valid_words(text: str) -> list[str]:
        """Valida si el texto contiene al menos una palabra en mayúsculas con solo letras alfabéticas."""
        palabras_mayusculas = re.findall(r'\b(?:[A-Z]{2,}(?:-[A-Z]{2,})*)\b', text)
        return palabras_mayusculas

    @staticmethod
    def summarize_text_differences(list1: list, list2: list) -> tuple:
        """Compara dos textos y verifica si son iguales."""

        if not list1 and not list2:
            print("  ❌ Ambos resultados están vacíos.")
            return ()

        if list1 == list2 and len(list1) == 1:
            print("  ✅ Los textos son iguales.")
            return tuple(list1)

        if len(list1) == 0 or len(list2) == 0:
            print(f"  ⚠️ El {"primer" if len(list1) == 0 else "segundo"} resultado está vacío.")
            return (" ".join(list2),) or ("".join(list1),)

        if list1 != list2 and (len(list1) == 1 and len(list2) == 1):
            print("  ⚠️ Los textos son diferentes.")
            return tuple(list1 + list2)

        if list1 != list2 and sorted([len(list1), len(list2)]) == [1, 2]:
            # Si uno de los textos tiene una sola palabra y el otro tiene dos palabras se comparan las palabras de ambos textos
            # Ej. ["CASCOS"] y ["CAS", "COS"]
            str1 = ''.join(list1)
            str2 = ''.join(list2)
            return (str1,) if str1 == str2 else (str1, str2)

        if list1 != list2:
            print("  ⚠️ Los textos son diferentes.")
            common_list: list = [
                palabra for palabra in list1 if palabra in list2]
            return (" ".join(common_list),)

        if len(list1) == len(list2) and len(list1) > 1:
            lista_opciones = []

            palabra_enlazada_guion: str = "-".join(list1)
            palabra_enlazada_espacio: str = " ".join(list1)
            palabra_unida: str = "".join(list1)
            palabra_separada: list = [palabra for palabra in list1]

            lista_opciones.extend([palabra_enlazada_guion, palabra_enlazada_espacio, palabra_unida, *palabra_separada])

            return tuple(lista_opciones)

        return tuple()

    @staticmethod
    def normalizar_palabras(palabras: list[str]):
        return list(map(lambda x: str.capitalize(x), palabras))
