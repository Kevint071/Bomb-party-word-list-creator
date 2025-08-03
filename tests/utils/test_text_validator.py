import pytest
from core.utils import TextValidator


@pytest.fixture
def validator():
    return TextValidator()


@pytest.mark.parametrize("list1,list2,expected", [
    ([], [], ()),
    (["CLARIDAD"], ["CLARIDAD"], ("CLARIDAD",)),
    (["CLARIDAD"], ["CLARO"], ("CLARIDAD", "CLARO")),
    (["CLARIDAD", "DOS"], ["SER", "CLARIDAD"], ("CLARIDAD",)),
    (["CLARIDAD"], ["CLA", "RIDAD"], ("CLARIDAD",)),
    (["CLARIDAD"], ["CLA", "RIDADE"], ("CLARIDAD", "CLARIDADE")),
    (["HOLA", "HELLO", "MUNDO"], ["MUNDO", "HELLO"], ("HELLO MUNDO",)),
    (["HEN-OF-THE-W00DS”"], ["HEN-OF-THE-W00DS”"], ("HEN-OF-THE-W00DS”",)),
    (["CLARO", "LUZ", "SER"], ["CLARO", "SER"], ("CLARO SER",)),
    (["ESTE", "OESTE"], ["ESTE", "OESTE"], ("ESTE-OESTE", "ESTE OESTE", "ESTEOESTE", "ESTE", "OESTE")),
    (["ACL", "ARA", "DO"], ["ACL","ARA", "DO"], ("ACL-ARA-DO", "ACL ARA DO", "ACLARADO", "ACL", "ARA", "DO")),

])
def test_summarize_text_differences(validator, list1, list2, expected):
    assert validator.summarize_text_differences(list1, list2) == expected


@pytest.mark.parametrize("text,expected", [
    ("", []),
    ("hola", []),
    ("hola A todOs", []),
    ("HOla a TODOS", ["TODOS"]),
    ("HOL4-A-TODOS”", ["TODOS"]),
    ("""\nHOLA\t a \n MIS\n COLEGAS""", ["HOLA", "MIS", "COLEGAS"])
])
def test_extract_valid_words(validator, text, expected):
    assert validator.extract_valid_words(text) == expected
