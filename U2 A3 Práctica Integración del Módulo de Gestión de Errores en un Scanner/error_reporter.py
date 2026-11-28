"""Formateo y presentación de errores con contexto de código y puntero (^)."""
from typing import List, Optional

from error_types import CompilerError

ANCHO_GUTTER = 4


class ErrorReporter:

    @staticmethod
    def get_line(source_code: str, linea: int) -> str:
        """Devuelve el texto de la línea (1-indexada) o '' si no existe."""
        lineas = source_code.split("\n")
        if 1 <= linea <= len(lineas):
            return lineas[linea - 1].rstrip("\r")
        return ""

    @staticmethod
    def build_pointer(texto_linea: str, columna: int, longitud: int = 1) -> str:
        """Construye la línea con el puntero '^' en la columna exacta.

        Los tabuladores del prefijo se conservan como '\\t' (en lugar de
        convertirlos en un solo espacio) para que el puntero quede alineado
        bajo el carácter correcto al imprimirse en consola.
        """
        indice = max(columna - 1, 0)
        prefijo = texto_linea[:indice]
        relleno = "".join("\t" if c == "\t" else " " for c in prefijo)
        relleno += " " * (indice - len(prefijo))  # columna más allá del fin
        return relleno + "^" * max(longitud, 1)

    @staticmethod
    def format_error(error: CompilerError,
                     source_code: Optional[str] = None) -> str:
        """Formatea un error/advertencia completo como texto."""
        cabecera = (f"[{error.codigo.codigo}] {error.nivel.value} "
                    f"{error.fase.value} — línea {error.linea}, "
                    f"columna {error.columna}: {error.mensaje}")
        partes = [cabecera]

        if source_code is not None:
            texto = ErrorReporter.get_line(source_code, error.linea)
            gutter = " " * ANCHO_GUTTER
            partes.append(f"{error.linea:>{ANCHO_GUTTER}} | {texto}")
            partes.append(
                f"{gutter} | "
                f"{ErrorReporter.build_pointer(texto, error.columna, error.longitud)}")

        if error.sugerencia:
            partes.append(f"     Sugerencia: {error.sugerencia}")
        return "\n".join(partes)

    @staticmethod
    def print_errors(errores: List[CompilerError],
                     warnings: List[CompilerError],
                     source_code: Optional[str] = None) -> None:
        """Imprime todos los errores y advertencias con contexto."""
        if errores:
            print(f"\n=== ERRORES ({len(errores)}) ===")
            for e in errores:
                print(ErrorReporter.format_error(e, source_code))
                print()

        if warnings:
            print(f"\n=== ADVERTENCIAS ({len(warnings)}) ===")
            for w in warnings:
                print(ErrorReporter.format_error(w, source_code))
                print()

        if not errores and not warnings:
            print("\n(Sin errores ni advertencias)")
        else:
            print(f"Resumen: {len(errores)} error(es), {len(warnings)} advertencia(s)\n")
