import sys

from Scanner import Scanner
from error_handler import ErrorHandler, FatalCompilerError
from error_reporter import ErrorReporter

# Código de ejemplo con errores léxicos (incluye un tabulador en la línea 2)
CODIGO_EJEMPLO = (
    'var x = 10;\n'
    '\tvar b = @ 5;\n'
    'var z = 12abc;\n'
    'var saludo = "hola mundo;\n'
)


def leer_codigo() -> str:
    """Lee el código desde un archivo (argumento) o usa el ejemplo."""
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            return f.read()
    return CODIGO_EJEMPLO


def main():
    code = leer_codigo()

    print("--- INICIANDO ANÁLISIS LÉXICO ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = []
    try:
        tokens = scanner.scan_tokens()
    except FatalCompilerError as fatal:
        print(f"\n💥 Error fatal: {fatal}")

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code
    )

    # 6. Resumen de estado
    if error_handler.has_errores:
        print("⚠  El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
        sys.exit(1)
    else:
        print("✅ Análisis léxico completado sin errores.")


if __name__ == "__main__":
    main()
