"""
tests/test_isbn10.py
Autor: Cristian - Tester QA Funcional
Pruebas unitarias para validación de ISBN-10
Cumple con: Caja negra, particiones de equivalencia, análisis de fronteras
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
    from src.isbn import is_valid_isbn10, normalize_isbn
except Exception:
    # Fallback: allow importing isbn module directly if project isn't using a "src" package layout.
    try:
        from isbn import is_valid_isbn10, normalize_isbn
    except Exception:
        # Re-raise with a clearer message for troubleshooting import issues
        raise ImportError("Could not import 'isbn' module from 'src' or top-level package. Ensure project 'src' layout or PYTHONPATH is configured.") from None

class TestISBN10:
    """Pruebas para la función is_valid_isbn10"""
    
    # ==================== ISBN-10 VÁLIDOS ====================
    @pytest.mark.parametrize("isbn", [
        "0-306-40615-2",    # Con guiones (de la actividad)
        "0471958697",       # Sin separadores (de la actividad)
        "0306406152",       # Otro formato válido (de la actividad)
        "0-80442957-X",     # Con 'X' final (de la actividad)
        "080442957X",       # Con X sin guiones
        "1-84356-028-3",    # Otro formato con guiones
    ])
    def test_valid_isbn10(self, isbn):
        """ISBN-10 válidos deben retornar True - Happy Path"""
        assert is_valid_isbn10(isbn) == True, f"ISBN válido falló: {isbn}"
    
    # ==================== ISBN-10 INVÁLIDOS ====================
    @pytest.mark.parametrize("isbn, razon", [
        # Análisis de fronteras - Longitudes
        ("030640615", "Muy corto (9 dígitos)"),           # Frontera: 9
        ("03064061520", "Muy largo (11 dígitos)"),        # Frontera: 11
        ("123456789", "9 dígitos"),                       # Frontera inferior
        ("12345678901", "11 dígitos"),                    # Frontera superior
        
        # Caracteres inválidos
        ("03064A6152", "Letra en medio"),
        ("030640615A", "Letra al final que no es X"),
        ("03X6406152", "X en posición incorrecta"),
        ("0306@406152", "Carácter especial"),
        ("0306 40615-2", "Espacios internos"),
        
        # Checksum incorrecto
        ("0306406151", "Checksum inválido"),
        ("0471958698", "Checksum incorrecto"),
        
        # Casos especiales
        ("", "Cadena vacía"),
        ("   ", "Solo espacios"),
        ("---------", "Solo guiones"),
        ("ABCDEFGHIJ", "Solo letras"),
    ])
    def test_invalid_isbn10(self, isbn, razon):
        """ISBN-10 inválidos deben retornar False - Unhappy Path"""
        assert is_valid_isbn10(isbn) == False, f"ISBN inválido pasó: {isbn} - Razón: {razon}"
    
    # ==================== PRUEBAS DE NORMALIZACIÓN ====================
    def test_normalization_preserves_validity(self):
        """La normalización no debe afectar la validez de ISBN válidos"""
        test_cases = [
            ("0-306-40615-2", "0306406152"),
            ("1-84356-028-3", "1843560283"),
            ("080442957X", "080442957X"),  # X se preserva
        ]
        
        for original, expected_normalized in test_cases:
            normalized = normalize_isbn(original)
            assert normalized == expected_normalized
            assert is_valid_isbn10(original) == True
            assert is_valid_isbn10(normalized) == True

    # ==================== FIXTURES PARA DATOS COMPARTIDOS ====================
    @pytest.fixture
    def valid_isbn10_cases(self):
        """Fixture con ISBN-10 válidos para reutilizar en múltiples tests"""
        return [
            "0306406152",
            "0-306-40615-2", 
            "080442957X",
            "0471958697"
        ]
    
    @pytest.fixture
    def invalid_isbn10_cases(self):
        """Fixture con ISBN-10 inválidos para reutilizar"""
        return [
            "030640615",    # Corto
            "03064061520",  # Largo  
            "03064A6152",   # Letra
            "0306406151",   # Checksum malo
        ]
    
    def test_fixture_valid_cases(self, valid_isbn10_cases):
        """Test que usa el fixture de casos válidos"""
        for isbn in valid_isbn10_cases:
            assert is_valid_isbn10(isbn) == True
    
    def test_fixture_invalid_cases(self, invalid_isbn10_cases):
        """Test que usa el fixture de casos inválidos"""
        for isbn in invalid_isbn10_cases:
            assert is_valid_isbn10(isbn) == False