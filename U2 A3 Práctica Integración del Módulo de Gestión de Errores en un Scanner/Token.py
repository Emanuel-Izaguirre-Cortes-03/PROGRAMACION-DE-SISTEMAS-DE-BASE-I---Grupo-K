"""Representación de un token con su posición en el código fuente."""
from typing import Any, Optional

from TokenTypes import TokenType


class Token:
    def __init__(self, tipo: TokenType, lexema: str, literal: Optional[Any] = None,
                 linea: int = 1, columna: int = 1, posicion: int = 0):
        self.tipo = tipo
        self.lexema = lexema
        self.literal = literal
        self.linea = linea
        self.columna = columna
        self.posicion = posicion

    def __repr__(self) -> str:
        return (f"Token({self.tipo.name}, {self.lexema!r}, {self.literal!r}, "
                f"línea={self.linea}, col={self.columna})")

    __str__ = __repr__
