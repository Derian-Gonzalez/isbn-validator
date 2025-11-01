# Plan de Pruebas - Validador de ISBN
**Actividad 05: Pruebas básicas de código de software**

---

## 1. Objetivo

Probar a fondo el módulo que valida códigos ISBN-10 e ISBN-13. La idea es asegurarnos de que funcione bien con ISBNs correctos y que también detecte cuando algo está mal (formato incorrecto, checksum erróneo, etc.).

Lo que buscamos específicamente:
- Que la normalización quite espacios y guiones como debe ser
- Que los algoritmos de checksum funcionen correctamente
- Que detecte automáticamente si es ISBN-10 o ISBN-13
- Que no explote con entradas raras o mal formadas
- Llegar a por lo menos 90% de cobertura de líneas y 85% de branches

---

## 2. Alcance

### Qué vamos a probar:
- Las 4 funciones principales: `normalize_isbn`, `is_valid_isbn10`, `is_valid_isbn13` y `detect_isbn`
- Casos válidos y casos donde debería fallar
- Valores en los límites (por ejemplo, 9 dígitos, 10 dígitos, 11 dígitos)
- Pruebas de caja negra (basadas en los requisitos) y caja blanca (viendo el código)
- Al menos 2 propiedades con property-based testing
- Algún mock o stub si es necesario

### Qué NO vamos a probar:
- Integración con bases de datos
- Interfaces gráficas
- Conversión entre ISBN-10 e ISBN-13
- Consultas a APIs externas

---

## 3. Supuestos

- El código usa funciones puras (sin efectos secundarios raros)
- No depende de librerías externas para la validación
- Seguimos el estándar ISO 2108 para ISBNs
- La 'X' en ISBN-10 vale 10 y solo va al final
- Los separadores válidos son espacios y guiones

---

## 4. Riesgos

| Qué puede salir mal | Probabilidad | Qué tan grave | Cómo lo evitamos |
|---------------------|--------------|---------------|------------------|
| Caracteres raros (Unicode, emojis) que no contemplamos | Media | Medio | Meter casos con símbolos extraños |
| ISBNs con formatos muy raros que confundan | Baja | Alto | Definir bien las reglas de normalización |
| Que falle el CI en GitHub | Media | Medio | Probar local primero y tener backups |
| No cubrir todas las ramas del código | Media | Alto | Revisar el reporte de cobertura con cuidado |
| Pruebas que a veces pasan y a veces no | Baja | Medio | Usar seeds fijas en los tests aleatorios |

---

## 5. Estrategia

Vamos a atacar esto desde varios ángulos:

**Caja negra:** Diseñar pruebas solo viendo los requisitos, sin meternos al código todavía.

**Caja blanca:** Ya con el código, asegurarnos de que todas las rutas se ejecuten (especialmente el caso de la 'X' y los errores).

**Property-based testing:** En vez de probar casos específicos, validar propiedades que siempre deben cumplirse. Por ejemplo:
- Si normalizas un ISBN dos veces, debe dar lo mismo que normalizarlo una vez
- Diferentes formatos del mismo ISBN deben validar igual

**Test doubles:** Si agregamos algo como un logger, usar un stub para no depender de él.

---

## 6. Particiones de Equivalencia

### ISBN-10

| Tipo de caso | Descripción | Ejemplo | Qué esperamos |
|--------------|-------------|---------|---------------|
| Válido normal | 10 dígitos, checksum OK | "0306406152" | Que pase |
| Válido con X | 9 dígitos + X al final | "080442957X" | Que pase |
| Checksum malo | Los dígitos no cuadran | "0306406151" | Que falle |
| Muy corto | Solo 9 dígitos | "030640615" | Que falle |
| Muy largo | Más de 10 dígitos | "03064061520" | Que falle |
| Letra donde no va | Tiene letras raras | "03064A6152" | Que falle |
| X en medio | La X no está al final | "03X6406152" | Que falle |
| Con guiones | Formato tipo "0-306-40615-2" | "0-306-40615-2" | Que pase después de normalizar |

### ISBN-13

| Tipo de caso | Descripción | Ejemplo | Qué esperamos |
|--------------|-------------|---------|---------------|
| Válido normal | 13 dígitos, checksum OK | "9780306406157" | Que pase |
| Checksum malo | Los dígitos no cuadran | "9780306406158" | Que falle |
| Muy corto | Solo 12 dígitos | "978030640615" | Que falle |
| Muy largo | Más de 13 dígitos | "97803064061570" | Que falle |
| Con letras | Tiene letras en vez de números | "978-ABC-123456" | Que falle |
| Con guiones | Formato tipo "978-3-16-148410-0" | "978-3-16-148410-0" | Que pase después de normalizar |

### Casos raros

| Tipo de caso | Qué es | Ejemplo | Qué esperamos |
|--------------|--------|---------|---------------|
| Vacío | String vacío | "" | Que falle |
| Solo espacios | Puro whitespace | "   " | Que falle |
| Solo guiones | Puros separadores | "---" | Que falle |
| Null/undefined | Valor nulo | null | Que falle sin romper todo |
| Separadores de más | Muchos guiones juntos | "978--3--16" | Que pase después de normalizar |

---

## 7. Análisis de Fronteras

Aquí probamos los valores límite porque ahí es donde suelen aparecer los bugs.

### Longitudes de ISBN-10

| En la frontera de... | Caso | Resultado esperado |
|---------------------|------|-------------------|
| Muy corto (9) | "030640615" | INVALID |
| Justo bien (10) | "0306406152" | VALID |
| Muy largo (11) | "03064061520" | INVALID |

### Longitudes de ISBN-13

| En la frontera de... | Caso | Resultado esperado |
|---------------------|------|-------------------|
| Muy corto (12) | "978030640615" | INVALID |
| Justo bien (13) | "9780306406157" | VALID |
| Muy largo (14) | "97803064061570" | INVALID |

### Casos especiales de checksum

| Qué probamos | Caso | Resultado esperado |
|--------------|------|-------------------|
| ISBN-10 con checksum 0 | "0471958697" | VALID |
| ISBN-10 con checksum 10 (X) | "080442957X" | VALID |
| ISBN-13 con checksum 0 | "9780306406157" | VALID |

### Caracteres en posiciones críticas

| Dónde está el problema | Caso | Resultado esperado |
|-----------------------|------|-------------------|
| Primera posición | "A306406152" | INVALID |
| Última posición (no X) | "030640615A" | INVALID |
| En medio | "0306@40615" | INVALID |

---

## 8. Casos de Prueba (resumen)

Vamos a tener como 30-35 casos en total, cubriendo:

- 8-10 casos de ISBN-10 válidos (con y sin X, con y sin separadores)
- 8-10 casos de ISBN-10 inválidos (todas las formas en que puede fallar)
- 6-8 casos de ISBN-13 válidos
- 6-8 casos de ISBN-13 inválidos
- 2-4 casos de la función detect_isbn
- 2-4 casos especiales (vacío, null, etc.)
- 2 propiedades para property-based testing

---

## 9. Métricas que queremos alcanzar

- **Cobertura de líneas:** Mínimo 90%
- **Cobertura de branches:** Mínimo 85%
- **Todas las funciones cubiertas:** 100%
- **Property-based tests:** Al menos 2
- **Mocks/stubs:** Al menos 1
- **Estado del CI:** Verde siempre

Si no llegamos al 90%/85%, hay que documentar por qué (por ejemplo, si hay código defensivo que nunca debería ejecutarse).

---

## 10. Herramientas

- **Para pruebas:** pytest (si es Python) o Jest (si es JavaScript)
- **Para cobertura:** pytest-cov o Istanbul
- **Para property-based:** Hypothesis (Python) o fast-check (JS)
- **CI/CD:** GitHub Actions
- **Control de versiones:** Git/GitHub

---

## 11. Calendario

| Fase | Qué se hace | Cuándo | Quién |
|------|-------------|--------|-------|
| Planeación | Este documento + README | Día 1-2 | Diego |
| Desarrollo | Código del módulo ISBN | Día 3-4 | William |
| Pruebas básicas | Tests unitarios + fixtures | Día 5-6 | Cristian |
| Pruebas avanzadas | Properties + mocks | Día 7 | Ignacio |
| Integración | CI/CD + reporte final | Día 8-9 | Derian |

---

## 12. Criterios para dar por terminado

Lo consideramos completo cuando:

1. Todas las particiones tienen al menos un caso de prueba
2. Todos los valores límite están probados
3. Se alcanzó la cobertura objetivo (o está justificado por qué no)
4. El CI está configurado y pasando
5. El reporte técnico documenta todo con evidencias

---

## Notas finales

Este plan puede cambiar conforme avancemos. Si encontramos algo raro o se nos ocurre algo mejor, lo actualizamos.

La idea es hacer pruebas inteligentes, no solo muchas pruebas. Calidad sobre cantidad.

---
