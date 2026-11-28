"""Manejador central de errores y advertencias del compilador."""
from typing import List

from error_types import ALL_ERRORS, CompilerError, NivelError


class FatalCompilerError(Exception):
    """Se lanza cuando se reporta un error de nivel FATAL."""

    def __init__(self, error: CompilerError):
        super().__init__(str(error))
        self.error = error


class ErrorHandler:
    def __init__(self):
        self.errores: List[CompilerError] = []
        self.warnings: List[CompilerError] = []
        self._fatal = False

    # ------------------------------------------------------------------
    # Banderas de estado
    # ------------------------------------------------------------------
    @property
    def has_errores(self) -> bool:
        return len(self.errores) > 0

    @property
    def has_warnings(self) -> bool:
        return len(self.warnings) > 0

    @property
    def has_fatal(self) -> bool:
        return self._fatal

    def clear(self) -> None:
        self.errores.clear()
        self.warnings.clear()
        self._fatal = False

    # ------------------------------------------------------------------
    # Reporte genérico
    # ------------------------------------------------------------------
    def report(self, clave: str, linea: int, columna: int,
               posicion: int = 0, longitud: int = 1, **datos) -> CompilerError:
        """Registra un error o advertencia del catálogo (ALL_ERRORS)."""
        if clave not in ALL_ERRORS:
            raise KeyError(f"Código de error no definido en el catálogo: {clave}")

        definicion = ALL_ERRORS[clave]
        error = CompilerError(
            codigo=definicion,
            mensaje=definicion.formatear(**datos),
            linea=linea,
            columna=columna,
            posicion=posicion,
            longitud=longitud,
            sugerencia=definicion.formatear_sugerencia(**datos),
        )

        if definicion.nivel == NivelError.WARNING:
            self.warnings.append(error)
        else:
            self.errores.append(error)

        if definicion.nivel == NivelError.FATAL:
            self._fatal = True
            raise FatalCompilerError(error)

        return error

    def report_fatal(self, detalle: str, linea: int, columna: int,
                     posicion: int = 0) -> CompilerError:
        return self.report("FATAL", linea, columna, posicion, detalle=detalle)

    # ------------------------------------------------------------------
    # Métodos utilitarios (léxicos)
    # ------------------------------------------------------------------
    def report_unknown_char(self, caracter: str, linea: int,
                            columna: int, posicion: int) -> CompilerError:
        return self.report("UNKNOWN_CHAR", linea, columna, posicion,
                           caracter=caracter)

    def report_unterminated_string(self, linea: int, columna: int,
                                   posicion: int) -> CompilerError:
        return self.report("UNTERMINATED_STRING", linea, columna, posicion)

    def report_invalid_number(self, lexema: str, linea: int,
                              columna: int, posicion: int) -> CompilerError:
        return self.report("INVALID_NUMBER", linea, columna, posicion,
                           longitud=len(lexema), lexema=lexema)

    def report_long_identifier(self, lexema: str, linea: int, columna: int,
                               posicion: int, maximo: int = 31) -> CompilerError:
        return self.report("LONG_IDENTIFIER", linea, columna, posicion,
                           longitud=len(lexema), largo=len(lexema),
                           maximo=maximo)

    # ------------------------------------------------------------------
    # Métodos utilitarios (sintácticos / semánticos, para fases futuras)
    # ------------------------------------------------------------------
    def report_unexpected_token(self, esperado: str, encontrado: str,
                                linea: int, columna: int,
                                posicion: int = 0) -> CompilerError:
        return self.report("UNEXPECTED_TOKEN", linea, columna, posicion,
                           esperado=esperado, encontrado=encontrado)

    def report_undeclared_variable(self, nombre: str, linea: int,
                                   columna: int, posicion: int = 0) -> CompilerError:
        return self.report("UNDECLARED_VARIABLE", linea, columna, posicion,
                           longitud=len(nombre), nombre=nombre)
