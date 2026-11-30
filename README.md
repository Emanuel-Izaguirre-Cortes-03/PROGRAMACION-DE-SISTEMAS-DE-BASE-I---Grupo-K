[README.md](https://github.com/user-attachments/files/35558672/README.md)

# PROGRAMACIÓN DE SISTEMAS DE BASE I — Grupo K

Repositorio con los cuadernillos y las prácticas desarrolladas en la materia **Programación de Sistemas de Base I**. Se trabaja la construcción de un **analizador léxico** (scanner) escrito a mano en Python, desde el reconocimiento de tokens hasta el manejo estructurado de errores.

**Autor:** Emanuel Izaguirre Cortés
**Grupo:** K

---

## 📁 Contenido del repositorio

| Carpeta | Descripción |
|---|---|
| `Actividades Colab/` | Cuadernillos de Google Colab trabajados en clase. |
| `U2 A2 Práctica Extensión de Validadores Léxicos en Token/` | Ampliación de la clase `Token` con métodos de validación y clasificación léxica. |
| `U2 A3 Práctica Integración del Módulo de Gestión de Errores/` | Integración de un gestor de errores en el analizador léxico, con reportes con contexto de código. |

---

## 🔹 U2 A2 — Extensión de Validadores Léxicos en Token

Complementa el analizador léxico con métodos auxiliares de validación en la clase `Token`:

- **Operadores:** aritméticos (`+ - * / %`), de comparación (`== != < > <= >=`) y lógicos (`y`, `o`, `!`).
- **Delimitadores y agrupación:** `( ) { } [ ] , . ; :`
- **Palabras clave de cierre:** `fin_si`, `fin_mientras`, `fin_para` y `fin_repetir`, registradas y vinculadas a su respectivo `TokenType`.

**Archivos:** `TokenTypes.py`, `Token.py`, `Scanner.py`, `main.py`

`main.py` incluye un script de pruebas que escanea un programa de ejemplo, clasifica cada token e imprime el resultado de las pruebas automáticas.

## 🔹 U2 A3 — Integración del Módulo de Gestión de Errores

Sustituye las excepciones directas del `Scanner` por reportes estructurados:

- **`error_types.py`**: niveles (`NivelError`), fases (`FaseError`), estructuras `ErrorCode` / `CompilerError` y catálogos de errores léxicos, sintácticos y semánticos.
- **`error_handler.py`**: almacena errores y advertencias, controla banderas de estado y errores fatales.
- **`error_reporter.py`**: muestra la línea del código fuente con un puntero `^` en la columna exacta del error, respetando tabuladores.
- **`Scanner.py` / `main.py`**: el scanner reporta al manejador de errores y el punto de entrada detiene la ejecución si hay errores.

Ejemplo de salida:

```
[LEX001] Error léxico — línea 2, columna 10: Carácter desconocido '@'
   2 |     var b = @ 5;
     |             ^
     Sugerencia: Elimina el carácter o verifica que pertenezca al lenguaje.
```

---

## ▶️ Cómo ejecutar

Requisitos: **Python 3.8 o superior** (no se necesitan librerías externas).

```bash
# Entrar a la carpeta de la práctica que se quiera ejecutar
cd "nombre-de-la-carpeta"

# Ejecutar el punto de entrada
python main.py
```

---

## 🛠️ Tecnologías

- Python 3
- Google Colab
- Git y GitHub
