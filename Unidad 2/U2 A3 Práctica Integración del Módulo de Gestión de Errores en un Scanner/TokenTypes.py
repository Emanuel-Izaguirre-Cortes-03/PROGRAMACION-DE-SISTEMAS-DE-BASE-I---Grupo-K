"""Tipos de token del lenguaje."""
from enum import Enum, auto


class TokenType(Enum):
    # Delimitadores
    PAREN_IZQ = auto()
    PAREN_DER = auto()
    LLAVE_IZQ = auto()
    LLAVE_DER = auto()
    CORCHETE_IZQ = auto()
    CORCHETE_DER = auto()
    COMA = auto()
    PUNTO = auto()
    PUNTO_COMA = auto()
    DOS_PUNTOS = auto()

    # Operadores
    ASIGNACION = auto()
    IGUAL = auto()
    DIFERENTE = auto()
    NOT = auto()
    MENOR = auto()
    MENOR_IGUAL = auto()
    MAYOR = auto()
    MAYOR_IGUAL = auto()
    SUMA = auto()
    RESTA = auto()
    MULTIPLICACION = auto()
    DIVISION = auto()
    MODULO = auto()

    # Literales e identificadores
    IDENTIFICADOR = auto()
    CADENA = auto()
    NUMERO = auto()

    # Palabras reservadas
    VAR = auto()
    SI = auto()
    SINO = auto()
    MIENTRAS = auto()
    PARA = auto()
    FUNCION = auto()
    RETORNAR = auto()
    IMPRIMIR = auto()
    VERDADERO = auto()
    FALSO = auto()
    NULO = auto()
    Y = auto()
    O = auto()

    # Especiales
    NUEVA_LINEA = auto()
    EOF = auto()
