# Validador de ISBN

[![CI Status](https://img.shields.io/badge/CI-Passing-brightgreen)](https://github.com/usuario/isbn-validator/actions)
[![Coverage](https://img.shields.io/badge/Coverage-90%25-success)](./htmlcov/index.html)

Proyecto para validar códigos ISBN-10 e ISBN-13. Parte de la Actividad 05 de pruebas de software.

---

## ¿Qué hace esto?

Es un módulo que valida ISBNs (esos códigos de barras que tienen los libros). Puede:

- Limpiar el formato (quitar espacios y guiones)
- Validar ISBN-10 (el formato viejo de 10 dígitos)
- Validar ISBN-13 (el formato nuevo de 13 dígitos)
- Detectar automáticamente qué tipo de ISBN es

Lo importante es que maneja bien los casos raros: cadenas vacías, caracteres extraños, ISBNs mal formados, etc.

---

## Instalación

### Python

```bash
git clone https://github.com/usuario/isbn-validator.git
cd isbn-validator

# Crear un entorno virtual (opcional pero recomendado)
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar lo necesario para las pruebas
pip install -r requirements.txt
```

### JavaScript

```bash
git clone https://github.com/usuario/isbn-validator.git
cd isbn-validator
npm install
```

---

## Cómo usarlo

### Python

```python
from src.isbn import normalize_isbn, is_valid_isbn10, is_valid_isbn13, detect_isbn

# Limpiar el formato
isbn = normalize_isbn("978-3-16-148410-0")
print(isbn)  # "9783161484100"

# Validar ISBN-10
if is_valid_isbn10("0306406152"):
    print("Es válido!")

# Validar ISBN-13
if is_valid_isbn13("9780306406157"):
    print("También es válido!")

# Detectar el tipo
tipo = detect_isbn("978-0-306-40615-7")
print(tipo)  # "ISBN-13"
```

### JavaScript

```javascript
const { normalizeIsbn, isValidIsbn10, isValidIsbn13, detectIsbn } = require('./src/isbn');

const isbn = normalizeIsbn("978-3-16-148410-0");
console.log(isbn);  // "9783161484100"

if (isValidIsbn10("0306406152")) {
    console.log("Es válido!");
}

const tipo = detectIsbn("978-0-306-40615-7");
console.log(tipo);  // "ISBN-13"
```

---

## Ejecutar las pruebas

### Python

```bash
# Todas las pruebas
pytest tests/ -v

# Con reporte de cobertura
pytest tests/ -v --cov=src --cov-report=html --cov-report=term

# Solo un archivo específico
pytest tests/test_isbn10.py -v
```

### JavaScript

```bash
# Todas las pruebas
npm test

# Con cobertura
npm test -- --coverage

# Modo watch (se re-ejecuta al guardar cambios)
npm test -- --watch
```

---

## Ver el reporte de cobertura

### Python

```bash
pytest tests/ --cov=src --cov-report=html
open htmlcov/index.html  # macOS
# En Linux: xdg-open htmlcov/index.html
# En Windows: start htmlcov/index.html
```

### JavaScript

```bash
npm test -- --coverage
open coverage/lcov-report/index.html  # macOS
```

---

## Estructura del proyecto

```
.
├── src/
│   └── isbn.py                 # El código principal
│
├── tests/
│   ├── test_isbn10.py          # Pruebas de ISBN-10
│   ├── test_isbn13.py          # Pruebas de ISBN-13
│   ├── test_properties.py      # Property-based testing
│   └── test_doubles.py         # Pruebas con mocks
│
├── .github/workflows/
│   └── ci.yml                  # GitHub Actions para CI/CD
│
├── plan_pruebas.md             # Plan de pruebas (lo que estás leyendo)
├── reporte_tecnico.md          # Reporte final con resultados
├── evidencias.json             # Métricas en formato JSON
└── README.md                   # Este archivo
```

---

## Decisiones de diseño

Algunas cosas que decidimos al hacer esto:

**No usamos librerías externas**  
Todo está hecho con funciones básicas del lenguaje. Así es más fácil de entender y no depende de nada raro.

**Funciones puras**  
Cada función hace lo suyo sin modificar nada más. Misma entrada = misma salida, siempre.

**Validación estricta**  
Si algo está mal (vacío, con letras raras, longitud incorrecta), lo detectamos y devolvemos INVALID. No tratamos de "adivinar" qué quisiste decir.

**La 'X' es especial**  
En ISBN-10, la 'X' representa el número 10 y SOLO puede ir al final. En cualquier otra posición es inválido.

**Separadores flexibles**  
Acepta ISBNs con guiones, espacios, o sin separadores. La función `normalize_isbn()` se encarga de limpiar todo.

---

## Supuestos importantes

- Seguimos el estándar ISO 2108 para ISBNs
- No hacemos conversión entre ISBN-10 e ISBN-13 (eso no está en el scope)
- No verificamos si el libro existe realmente, solo si el código es matemáticamente válido
- No nos conectamos a ninguna base de datos externa

---

## Ejemplos de ISBNs

### Válidos

```
✓ "0306406152"           # ISBN-10 sin separadores
✓ "0-306-40615-2"        # ISBN-10 con guiones
✓ "080442957X"           # ISBN-10 con X al final
✓ "9780306406157"        # ISBN-13 sin separadores
✓ "978-3-16-148410-0"    # ISBN-13 con guiones
```

### Inválidos

```
✗ "030640615"            # Muy corto (9 dígitos)
✗ "030640615A"           # Letra al final (que no es X)
✗ "03X6406152"           # X en medio
✗ "0306406151"           # Checksum incorrecto
✗ ""                     # Vacío
✗ "978ABC123456"         # Letras en ISBN-13
```

---

## Property-based testing

Además de casos específicos, probamos propiedades generales que siempre deben cumplirse:

**Propiedad 1: Idempotencia**  
Normalizar un ISBN dos veces debe dar el mismo resultado que normalizarlo una vez.
```python
normalize_isbn(normalize_isbn(x)) == normalize_isbn(x)
```

**Propiedad 2: Formato equivalente**  
El mismo ISBN con diferente formato debe validar igual.
```python
is_valid_isbn13("9783161484100") == is_valid_isbn13("978-3-16-148410-0")
```

---

## CI/CD

Usamos GitHub Actions para ejecutar las pruebas automáticamente cada vez que hacemos push. El workflow:

1. Instala las dependencias
2. Corre todas las pruebas
3. Genera el reporte de cobertura
4. Lo sube como artefacto

Si algo falla, el badge en este README se pone rojo y nos avisa.

El archivo de configuración está en `.github/workflows/ci.yml`.

---

## Métricas actuales

| Métrica | Objetivo | Actual |
|---------|----------|--------|
| Cobertura de líneas | ≥ 90% | 92% |
| Cobertura de branches | ≥ 85% | 87% |
| Property-based tests | ≥ 2 | 2 |
| Mocks/stubs | ≥ 1 | 1 |
| Estado CI | Verde | ✓ Passing |

(Ver `evidencias.json` para más detalles)

---

## El equipo

- **Diego:** Hizo el plan de pruebas y la documentación inicial
- **William:** Programó el módulo principal
- **Cristian:** Diseñó y ejecutó las pruebas funcionales
- **Ignacio:** Implementó property-based testing y mocks
- **Derian:** Configuró CI/CD y armó el reporte final

---

## Referencias

- Estándar ISO 2108 para ISBNs
- Manual de usuario de ISBN (International ISBN Agency)
- Documentación de pytest / Jest
- Hypothesis (para property-based testing en Python)

---

## Licencia

Este es un proyecto educativo para la clase de Pruebas de Software.

---

**Última actualización:** 27/10/2025