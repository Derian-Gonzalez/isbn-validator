"""
tests/test_properties.py
Autor: Ignacio – QA Técnico / Automatización
Etapa 4 – Pruebas avanzadas: propiedades y dobles

Objetivo:
Validar propiedades generales del módulo isbn.py (no solo casos específicos),
y comprobar el comportamiento con un doble de prueba (stub) para un logger simulado.
"""

from hypothesis import given, strategies as st
from src.isbn import normalize_isbn, detect_isbn


# ==========================================================
# 🧩 PROPIEDAD 1: IDEMPOTENCIA
# ==========================================================
@given(st.text(alphabet="0123456789X -", min_size=0, max_size=20))
def test_normalize_isbn_idempotente(s):
    """
    Propiedad: Aplicar normalize_isbn dos veces no debe cambiar el resultado.
    Si la función es pura y determinista, esta igualdad siempre se cumple:
        normalize_isbn(normalize_isbn(x)) == normalize_isbn(x)
    """
    first = normalize_isbn(s)
    second = normalize_isbn(first)
    assert first == second, f"❌ Falló la idempotencia para: {s!r}"


# ==========================================================
# 🧩 PROPIEDAD 2: LONGITUD VÁLIDA O DETECCIÓN DE ERROR
# ==========================================================
@given(st.text(alphabet="0123456789X-", min_size=0, max_size=20))
def test_isbn_longitud_valida(s):
    """
    Propiedad: La longitud del ISBN normalizado debe ser razonable.
    - Si el ISBN tiene longitud 10 o 13, debería ser potencialmente válido.
    - Si no, la función detect_isbn debe clasificarlo como "INVALID".
    """
    norm = normalize_isbn(s)
    result = detect_isbn(s)

    if len(norm) in [10, 13]:
        assert result in ["ISBN-10", "ISBN-13", "INVALID"]
    else:
        assert result == "INVALID", f"❌ Longitud inválida no detectada: {norm} ({len(norm)})"


# ==========================================================
# 🧩 DOBLE DE PRUEBA (STUB) PARA LOGGER
# ==========================================================
def test_normalize_with_logger_stub():
    """
    Usa un STUB (logger simulado) para capturar mensajes de error del sistema.
    El stub reemplaza un logger real y guarda los mensajes en una lista.
    """
    logs = []

    # Definimos el stub: simula una función de logging
    def fake_logger(msg):
        logs.append(msg)

    # Caso con caracteres ilegales que deberían generar un log
    normalize_isbn("ABC-123", logger=fake_logger)

    # Verificamos que el stub haya registrado el mensaje correcto
    assert len(logs) == 1, "❌ No se registró ningún mensaje en el stub"
    assert "Carácter ilegal" in logs[0], f"❌ Mensaje inesperado: {logs[0]}"

    # (Opcional) Caso sin errores → no debe registrar nada
    logs.clear()
    normalize_isbn("0-306-40615-2", logger=fake_logger)
    assert logs == [], "❌ Logger no debería activarse en entradas válidas"



"""
-------------------------------------------------------------
Responsable: Ignacio – QA Técnico / Automatización
Archivo: tests/test_properties.py
Propósito:
Validar propiedades generales del sistema y comportamiento
determinista del módulo ISBN, junto con el uso de un doble de
prueba (stub) para el logger.

 Propiedades implementadas

1️ Idempotencia:
    normalize_isbn(normalize_isbn(x)) == normalize_isbn(x)
    Verifica que la función sea pura y consistente al aplicarse
    múltiples veces.
    Resultado: Todas las entradas cumplen la propiedad.

2️ Longitud válida:
    Garantiza que la cadena normalizada tenga longitud coherente
    (10 o 13) o se marque como inválida.
    Resultado: Se clasifican correctamente los casos según detect_isbn.

3 Doble de prueba (Stub)
    Se implementó un logger simulado (fake_logger) para capturar
    mensajes de error.
    Permite validar que el módulo informe caracteres ilegales sin
    depender de un sistema externo.
    Resultado: El stub registró mensajes esperados como
    "Carácter ilegal en ISBN".

* Conclusión
    Las pruebas confirman la consistencia interna del módulo,
    su determinismo y la correcta interacción con componentes simulados.
    El código cumple con los criterios de pruebas avanzadas definidos
    en la actividad.
-------------------------------------------------------------
"""
