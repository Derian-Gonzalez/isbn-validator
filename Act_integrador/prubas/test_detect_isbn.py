"""
tests/test_detect_isbn.py
Autor: Cristian - Tester QA Funcional
Pruebas para la función detect_isbn - Caja negra
"""

import sys
from pathlib import Path
import pytest

# Ensure project root (the directory that contains "src") is on sys.path so "src.isbn" can be imported.
# Walk up parent directories until a "src" folder is found and add that parent to sys.path.
_current_file = Path(__file__).resolve()
for parent in ([_current_file] + list(_current_file.parents)):
    if (parent / "src").is_dir():
        sys.path.insert(0, str(parent))
        break

try:
    from src.isbn import detect_isbn
except Exception:
    # Fallback: allow importing isbn module directly if project isn't using a "src" package layout.
    try:
        from isbn import detect_isbn
    except Exception:
        # Re-raise with a clearer message for troubleshooting import issues
        raise ImportError("Could not import 'isbn' module from 'src' or top-level package. Ensure project 'src' layout or PYTHONPATH is configured.") from None

class TestDetectISBN:
    """Pruebas para la f
    unción detect_isbn"""
    
    # ==================== DETECCIÓN ISBN-10 ====================
    @pytest.mark.parametrize("isbn, expected", [
        ("0306406152", "ISBN-10"),
        ("0-306-40615-2", "ISBN-10"),
        ("080442957X", "ISBN-10"),
        ("0471958697", "ISBN-10"),
    ])
    def test_detect_isbn10(self, isbn, expected):
        """Debe detectar correctamente ISBN-10 válidos"""
        assert detect_isbn(isbn) == expected, f"Detección falló para: {isbn}"
    
    # ==================== DETECCIÓN ISBN-13 ====================
    @pytest.mark.parametrize("isbn, expected", [
        ("9780306406157", "ISBN-13"),
        ("978-0-306-40615-7", "ISBN-13"),
        ("978-3-16-148410-0", "ISBN-13"),
        ("9791091146135", "ISBN-13"),
    ])
    def test_detect_isbn13(self, isbn, expected):
        """Debe detectar correctamente ISBN-13 válidos"""
        assert detect_isbn(isbn) == expected, f"Detección falló para: {isbn}"
    
    # ==================== DETECCIÓN INVALIDOS ====================
    @pytest.mark.parametrize("isbn, razon", [
        # Longitudes incorrectas
        ("030640615", "9 dígitos"),
        ("978030640615", "12 dígitos"),
        ("03064061520", "11 dígitos"),
        ("97803064061570", "14 dígitos"),
        
        # Checksum incorrecto pero longitud correcta
        ("0306406151", "ISBN-10 checksum malo"),
        ("9780306406158", "ISBN-13 checksum malo"),
        
        # Caracteres inválidos
        ("ABC123", "Solo letras"),
        ("978-ABC-123456", "Letras en ISBN-13"),
        ("03X6406152", "X en medio"),
        
        # Casos edge
        ("", "Vacío"),
        ("123456789", "Longitud incorrecta"),
        ("1234567890123", "ISBN-13 inválido"),
    ])
    def test_detect_invalid(self, isbn, razon):
        """Debe detectar correctamente ISBNs inválidos"""
        assert detect_isbn(isbn) == "INVALID", f"INVALID no detectado: {isbn} - Razón: {razon}"
    
    # ==================== PROPIEDAD: CONSISTENCIA ====================
    def test_detect_consistency(self):
        """Mismo ISBN con diferente formato debe detectarse igual"""
        test_cases = [
            ("0306406152", "0-306-40615-2"),          # ISBN-10
            ("9780306406157", "978-0-306-40615-7"),   # ISBN-13
        ]
        
        for sin_separadores, con_separadores in test_cases:
            resultado1 = detect_isbn(sin_separadores)
            resultado2 = detect_isbn(con_separadores)
            assert resultado1 == resultado2, f"Inconsistencia: {sin_separadores} vs {con_separadores}"