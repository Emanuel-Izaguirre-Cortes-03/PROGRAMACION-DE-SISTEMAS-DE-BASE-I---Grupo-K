"""Catálogo y estructuras de errores del compilador."""
from dataclasses import dataclass
from enum import Enum
from typing import Dict, Optional


class NivelError(Enum):
    """Gravedad del problema detectado."""
    WARNING = "Advertencia"
    ERROR = "Error"
    FATAL = "Error fatal"


class FaseError(Enum):
    """Fase de compilación donde se detectó el problema."""
    LEXICA = "léxico"
    SINTACTICA = "sintáctico"
    SEMANTICA = "semántico"


@dataclass(frozen=True)
class ErrorCode:
    """Definición (plantilla) de un tipo de error del catálogo."""
    codigo: str
    plantilla: str
    nivel: NivelError
    fase: FaseError
    sugerencia: Optional[str] = None

    @staticmethod
    def _rellenar(texto: str, datos: dict) -> str:
        try:
            return texto.format(**datos)
        except (KeyError, IndexError):
            return texto

    def formatear(self, **datos) -> str:
        """Rellena la plantilla del mensaje con los datos recibidos."""
        return self._rellenar(self.plantilla, datos)

    def formatear_sugerencia(self, **datos) -> Optional[str]:
        if self.sugerencia is None:
            return None
        return self._rellenar(self.sugerencia, datos)


@dataclass
class CompilerError:
    """Instancia concreta de un error detectado en el código fuente."""
    codigo: ErrorCode
    mensaje: str
    linea: int
    columna: int
    posicion: int = 0
    longitud: int = 1
    sugerencia: Optional[str] = None

    @property
    def nivel(self) -> NivelError:
        return self.codigo.nivel

    @property
    def fase(self) -> FaseError:
        return self.codigo.fase

    @property
    def es_warning(self) -> bool:
        return self.codigo.nivel == NivelError.WARNING

    def __str__(self) -> str:
        return (f"[{self.codigo.codigo}] {self.nivel.value} {self.fase.value} "
                f"(línea {self.linea}, columna {self.columna}): {self.mensaje}")


# ----------------------------------------------------------------------
# Diccionarios de códigos de error
# ----------------------------------------------------------------------
LEXICAL_ERRORS: Dict[str, ErrorCode] = {
    "UNKNOWN_CHAR": ErrorCode(
        "LEX001", "Carácter desconocido '{caracter}'",
        NivelError.ERROR, FaseError.LEXICA,
        "Elimina el carácter o verifica que pertenezca al lenguaje."),
    "UNTERMINATED_STRING": ErrorCode(
        "LEX002", "Cadena sin terminar: falta la comilla de cierre '\"'",
        NivelError.ERROR, FaseError.LEXICA,
        "Agrega una comilla doble (\") al final de la cadena."),
    "INVALID_NUMBER": ErrorCode(
        "LEX003", "Número mal formado '{lexema}'",
        NivelError.ERROR, FaseError.LEXICA,
        "Los identificadores no pueden empezar con un dígito."),
    "LONG_IDENTIFIER": ErrorCode(
        "LEX101", "Identificador demasiado largo ({largo} caracteres)",
        NivelError.WARNING, FaseError.LEXICA,
        "Usa nombres de máximo {maximo} caracteres."),
}

SYNTAX_ERRORS: Dict[str, ErrorCode] = {
    "UNEXPECTED_TOKEN": ErrorCode(
        "SYN001", "Se esperaba {esperado} pero se encontró '{encontrado}'",
        NivelError.ERROR, FaseError.SINTACTICA),
    "MISSING_CLOSING_PAREN": ErrorCode(
        "SYN002", "Falta el paréntesis de cierre ')'",
        NivelError.ERROR, FaseError.SINTACTICA,
        "Revisa que cada '(' tenga su ')' correspondiente."),
    "UNEXPECTED_EOF": ErrorCode(
        "SYN003", "Fin de archivo inesperado",
        NivelError.FATAL, FaseError.SINTACTICA),
}

SEMANTIC_ERRORS: Dict[str, ErrorCode] = {
    "UNDECLARED_VARIABLE": ErrorCode(
        "SEM001", "La variable '{nombre}' no ha sido declarada",
        NivelError.ERROR, FaseError.SEMANTICA,
        "Declara la variable antes de usarla."),
    "REDECLARED_VARIABLE": ErrorCode(
        "SEM002", "La variable '{nombre}' ya fue declarada",
        NivelError.ERROR, FaseError.SEMANTICA),
    "TYPE_MISMATCH": ErrorCode(
        "SEM003", "Tipos incompatibles: '{izquierda}' y '{derecha}'",
        NivelError.ERROR, FaseError.SEMANTICA),
    "UNUSED_VARIABLE": ErrorCode(
        "SEM101", "La variable '{nombre}' se declara pero nunca se usa",
        NivelError.WARNING, FaseError.SEMANTICA),
}

# Error genérico para fallos fatales reportados manualmente
GENERAL_ERRORS: Dict[str, ErrorCode] = {
    "FATAL": ErrorCode(
        "GEN001", "{detalle}", NivelError.FATAL, FaseError.LEXICA),
}

# Catálogo unificado: la clave es el nombre simbólico del error
ALL_ERRORS: Dict[str, ErrorCode] = {
    **LEXICAL_ERRORS, **SYNTAX_ERRORS, **SEMANTIC_ERRORS, **GENERAL_ERRORS,
}
