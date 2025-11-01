"""
tests/test_isbn13.py  
Autor: Cristian - Tester QA Funcional
Pruebas unitarias para validación de ISBN-13
Cumple con: Caja negra, particiones de equivalencia, análisis de fronteras
"""

import pytest
from src.isbn import is_valid_isbn13, normalize_isbn

class TestISBN13:
    """Pruebas para la función is_valid_isbn13"""
    
    # ==================== ISBN-13 VÁLIDOS ====================
    @pytest.mark.parametrize("isbn", [
        "9780306406157",           # Sin separadores (de la actividad)
        "978-0-306-40615-7",       # Con guiones
        "978-3-16-148410-0",       # Con guiones (de la actividad)
        "9791091146135",           # Prefijo 979
        "9780123456786",           # Otro válido
    ])
    def test_valid_isbn13(self, isbn):
        """ISBN-13 válidos deben retornar True"""
        assert is_valid_isbn13(isbn) == True, f"ISBN-13 válido falló: {isbn}"
    
    # ==================== ISBN-13 INVÁLIDOS ====================
    @pytest.mark.parametrize("isbn, razon", [
        # Análisis de fronteras - Longitudes
        ("978030640615", "Muy corto (12 dígitos)"),        # Frontera: 12
        ("97803064061570", "Muy largo (14 dígitos)"),      # Frontera: 14
        ("123456789012", "12 dígitos"),                    # Frontera inferior
        ("12345678901234", "14 dígitos"),                  # Frontera superior
        
        # Caracteres inválidos
        ("978030640615X", "Letra X al final"),
        ("9780306X06157", "Letra X en medio"),
        ("97A0306406157", "Letra al inicio"),
        ("978-ABC-123456", "Letras en medio"),
        ("978@0306406157", "Carácter especial"),
        
        # Checksum incorrecto
        ("9780306406158", "Checksum inválido"),
        ("9783161484101", "Checksum incorrecto"),
        
        # Casos especiales
        ("", "Cadena vacía"),
        ("   ", "Solo espacios"),
        ("-------------", "Solo guiones"),
    ])
    def test_invalid_isbn13(self, isbn, razon):
        """ISBN-13 inválidos deben retornar False"""
        assert is_valid_isbn13(isbn) == False, f"ISBN-13 inválido pasó: {isbn} - Razón: {razon}"
    
    # ==================== PROPIEDAD: SOLO DÍGITOS ====================
    def test_isbn13_only_digits_allowed(self):
        """ISBN-13 no permite letras en ninguna posición"""
        letter_cases = [
            "978030640615X",      # X al final
            "9780306X06157",      # X en medio  
            "97A0306406157",      # Letra al inicio
            "97803064O6157",      # O en lugar de 0
        ]
        
        for isbn in letter_cases:
            assert is_valid_isbn13(isbn) == False, f"Letras permitidas incorrectamente: {isbn}"

    # ==================== FIXTURES ====================
    @pytest.fixture
    def valid_isbn13_cases(self):
        """Fixture con ISBN-13 válidos"""
        return [
            "9780306406157",
            "978-3-16-148410-0", 
            "9791091146135"
        ]
    
    @pytest.fixture  
    def invalid_isbn13_cases(self):
        """Fixture con ISBN-13 inválidos"""
        return [
            "978030640615",      # Corto
            "97803064061570",    # Largo
            "9780306406158",     # Checksum malo
            "978-ABC-123456",    # Letras
        ]