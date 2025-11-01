"""
Módulo isbn.py
Desarrollador: William
Actividad 05 - Pruebas básicas de código de software

Implementa la validación de códigos ISBN-10 e ISBN-13.
Cumple con las reglas del estándar ISO 2108.
"""

def normalize_isbn(s: str) -> str:
    """Elimina espacios y guiones, valida caracteres y retorna el ISBN limpio."""
    if not s:
        raise ValueError("El ISBN no puede estar vacío.")

    s = s.replace(" ", "").replace("-", "").upper()

    if not all(ch.isdigit() or (ch == "X" and i == len(s) - 1) for i, ch in enumerate(s)):
        raise ValueError("El ISBN contiene caracteres no válidos.")

    return s


def is_valid_isbn10(s: str) -> bool:
    """Valida si una cadena cumple las reglas del ISBN-10."""
    try:
        s = normalize_isbn(s)
    except ValueError:
        return False

    if len(s) != 10:
        return False

    total = 0
    for i, ch in enumerate(s):
        if ch == "X":
            if i != 9:
                return False
            value = 10
        else:
            value = int(ch)
        total += value * (10 - i)

    return total % 11 == 0


def is_valid_isbn13(s: str) -> bool:
    """Valida si una cadena cumple las reglas del ISBN-13."""
    try:
        s = normalize_isbn(s)
    except ValueError:
        return False

    if len(s) != 13 or not s.isdigit():
        return False

    total = sum(int(ch) * (1 if i % 2 == 0 else 3) for i, ch in enumerate(s))
    return total % 10 == 0


def detect_isbn(s: str) -> str:
    """Detecta si la cadena corresponde a un ISBN-10, ISBN-13 o es inválida."""
    try:
        s = normalize_isbn(s)
    except ValueError:
        return "INVALID"

    if len(s) == 10 and is_valid_isbn10(s):
        return "ISBN-10"
    elif len(s) == 13 and is_valid_isbn13(s):
        return "ISBN-13"
    return "INVALID"


if __name__ == "__main__":
    # Pruebas rápidas
    ejemplos = [
        "0-306-40615-2",
        "0471958697",
        "0-8044-2957-X",
        "9780306406157",
        "978-3-16-148410-0",
        "1234567890",
        "abcdefghij"
    ]

    for e in ejemplos:
        print(f"{e} → {detect_isbn(e)}")
