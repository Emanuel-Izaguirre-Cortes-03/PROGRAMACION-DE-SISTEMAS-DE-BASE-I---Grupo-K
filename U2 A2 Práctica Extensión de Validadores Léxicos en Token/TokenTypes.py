"""Catálogo de tipos de token del lenguaje."""
from enum import Enum, auto


class TokenType(Enum):
    # --- Delimitadores y símbolos de agrupación ---
    PAREN_IZQ = auto()       # (
    PAREN_DER = auto()       # )
    LLAVE_IZQ = auto()       # {
    LLAVE_DER = auto()       # }
    CORCHETE_IZQ = auto()    # [
    CORCHETE_DER = auto()    # ]
    COMA = auto()            # ,
    PUNTO = auto()           # .
    PUNTO_COMA = auto()      # ;
    DOS_PUNTOS = auto()      # :

    # --- Operadores aritméticos ---
    SUMA = auto()            # +
    RESTA = auto()           # -
    MULTIPLICACION = auto()  # *
    DIVISION = auto()        # /
    MODULO = auto()          # %

    # --- Operadores de asignación y comparación ---
    ASIGNACION = auto()      # =
    IGUAL = auto()           # ==
    DIFERENTE = auto()       # !=
    MENOR = auto()           # <
    MAYOR = auto()           # >
    MENOR_IGUAL = auto()     # <=
    MAYOR_IGUAL = auto()     # >=

    # --- Operadores lógicos ---
    Y = auto()               # y
    O = auto()               # o
    NOT = auto()             # !

    # --- Literales e identificadores ---
    ID = auto()
    NUMERO = auto()
    CADENA = auto()
    COLOR = auto()
    DIRECCION = auto()

    # --- Palabras clave de apertura / generales ---
    VAR = auto()
    SI = auto()
    SINO = auto()
    ENTONCES = auto()
    MIENTRAS = auto()
    HACER = auto()
    PARA = auto()
    REPETIR = auto()
    FUNCION = auto()
    RETORNAR = auto()
    IMPRIMIR = auto()
    VERDADERO = auto()
    FALSO = auto()
    NULO = auto()

    # --- Palabras clave de cierre ---
    FIN_SI = auto()
    FIN_MIENTRAS = auto()
    FIN_PARA = auto()
    FIN_REPETIR = auto()

    # --- Especiales ---
    COMENTARIO = auto()
    NUEVA_LINEA = auto()
    EOF = auto()


# Tabla de palabras reservadas: lexema -> TokenType
# Aquí quedan registradas y vinculadas las palabras clave de cierre.
PALABRAS_CLAVE = {
    "var": TokenType.VAR,
    "si": TokenType.SI,
    "sino": TokenType.SINO,
    "entonces": TokenType.ENTONCES,
    "mientras": TokenType.MIENTRAS,
    "hacer": TokenType.HACER,
    "para": TokenType.PARA,
    "repetir": TokenType.REPETIR,
    "funcion": TokenType.FUNCION,
    "retornar": TokenType.RETORNAR,
    "imprimir": TokenType.IMPRIMIR,
    "verdadero": TokenType.VERDADERO,
    "falso": TokenType.FALSO,
    "nulo": TokenType.NULO,
    # Operadores lógicos escritos como palabra
    "y": TokenType.Y,
    "o": TokenType.O,
    # Palabras clave de cierre
    "fin_si": TokenType.FIN_SI,
    "fin_mientras": TokenType.FIN_MIENTRAS,
    "fin_para": TokenType.FIN_PARA,
    "fin_repetir": TokenType.FIN_REPETIR,
}
