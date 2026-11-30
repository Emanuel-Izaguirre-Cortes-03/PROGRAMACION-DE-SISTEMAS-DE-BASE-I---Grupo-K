"""Token con métodos auxiliares de validación (estilo de las notas de clase)."""
from typing import Any, Optional

from TokenTypes import TokenType


class Token:
    # ------------------------------------------------------------------
    # Conjuntos de clasificación (por TokenType)
    # ------------------------------------------------------------------
    ARITHMETIC_OPERATORS = [
        TokenType.SUMA, TokenType.RESTA, TokenType.MULTIPLICACION,
        TokenType.DIVISION, TokenType.MODULO,
    ]
    COMPARISON_OPERATORS = [
        TokenType.IGUAL, TokenType.DIFERENTE, TokenType.MENOR,
        TokenType.MAYOR, TokenType.MENOR_IGUAL, TokenType.MAYOR_IGUAL,
    ]
    LOGICAL_OPERATORS = [TokenType.Y, TokenType.O, TokenType.NOT]
    CLOSING_KEYWORDS = [
        TokenType.FIN_SI, TokenType.FIN_MIENTRAS,
        TokenType.FIN_PARA, TokenType.FIN_REPETIR,
    ]

    # ------------------------------------------------------------------
    # Conjuntos de clasificación (por lexema)
    # ------------------------------------------------------------------
    ARITHMETIC_LEXEMES = ("+", "-", "*", "/", "%")
    COMPARISON_LEXEMES = ("==", "!=", "<", ">", "<=", ">=")
    LOGICAL_LEXEMES = ("y", "o", "!")
    DELIMITER_LEXEMES = (",", ".", ";", ":")
    GROUPING_LEXEMES = ("(", ")", "{", "}", "[", "]")
    CLOSING_LEXEMES = ("fin_si", "fin_mientras", "fin_para", "fin_repetir")

    def __init__(self, type: TokenType, lexeme: str, literal: Optional[Any] = None,
                 line: int = 1, column: int = 1):
        self.type = type
        self.lexeme = lexeme
        self.literal = literal
        self.line = line
        self.column = column

    # ------------------------------------------------------------------
    # Métodos base
    # ------------------------------------------------------------------
    def is_type(self, token_type: TokenType) -> bool:
        return self.type == token_type

    def matches(self, token_type: TokenType, lexeme: Optional[str] = None) -> bool:
        """True si coincide el tipo y (opcionalmente) el lexema."""
        if self.type != token_type:
            return False
        return lexeme is None or self.lexeme == lexeme

    # ------------------------------------------------------------------
    # Operadores
    # ------------------------------------------------------------------
    def is_arithmetic_operator(self) -> bool:
        """+  -  *  /  %"""
        return self.type in Token.ARITHMETIC_OPERATORS

    def is_comparison_operator(self) -> bool:
        """==  !=  <  >  <=  >="""
        return self.type in Token.COMPARISON_OPERATORS

    def is_logical_operator(self) -> bool:
        """y  o  !"""
        return self.type in Token.LOGICAL_OPERATORS

    def is_operator(self) -> bool:
        return (self.is_arithmetic_operator()
                or self.is_comparison_operator()
                or self.is_logical_operator())

    # ------------------------------------------------------------------
    # Delimitadores y agrupación
    # ------------------------------------------------------------------
    def is_delimiter(self) -> bool:
        return self.type in [
            TokenType.DOS_PUNTOS,
            TokenType.COMA,
            TokenType.PUNTO,
            TokenType.PUNTO_COMA,
        ]

    def is_grouping(self) -> bool:
        return self.type in [
            TokenType.CORCHETE_IZQ,
            TokenType.CORCHETE_DER,
            TokenType.PAREN_IZQ,
            TokenType.PAREN_DER,
            TokenType.LLAVE_IZQ,
            TokenType.LLAVE_DER,
        ]

    def is_parenthesis(self) -> bool:
        return self.type in [TokenType.PAREN_IZQ, TokenType.PAREN_DER]

    def is_brace(self) -> bool:
        return self.type in [TokenType.LLAVE_IZQ, TokenType.LLAVE_DER]

    def is_bracket(self) -> bool:
        return self.type in [TokenType.CORCHETE_IZQ, TokenType.CORCHETE_DER]

    # ------------------------------------------------------------------
    # Palabras clave de cierre
    # ------------------------------------------------------------------
    def is_end_if(self) -> bool:
        return self.matches(TokenType.FIN_SI, "fin_si")

    def is_end_while(self) -> bool:
        return self.matches(TokenType.FIN_MIENTRAS, "fin_mientras")

    def is_end_for(self) -> bool:
        return self.matches(TokenType.FIN_PARA, "fin_para")

    def is_end_repeat(self) -> bool:
        return self.matches(TokenType.FIN_REPETIR, "fin_repetir")

    def is_closing_keyword(self) -> bool:
        return self.type in Token.CLOSING_KEYWORDS

    # ------------------------------------------------------------------
    # Otros tipos (como en las notas de clase)
    # ------------------------------------------------------------------
    def is_color(self) -> bool:
        return self.is_type(TokenType.COLOR)

    def is_direction(self) -> bool:
        return self.is_type(TokenType.DIRECCION)

    def is_identifier(self) -> bool:
        return self.is_type(TokenType.ID)

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    def is_comment(self) -> bool:
        return self.is_type(TokenType.COMENTARIO)

    # Estructuras de control específicas
    def is_if(self) -> bool:
        return self.matches(TokenType.SI, "si")

    def is_else(self) -> bool:
        return self.matches(TokenType.SINO, "sino")

    def is_while(self) -> bool:
        return self.matches(TokenType.MIENTRAS, "mientras")

    def is_for(self) -> bool:
        return self.matches(TokenType.PARA, "para")

    def is_repeat(self) -> bool:
        return self.matches(TokenType.REPETIR, "repetir")

    # ------------------------------------------------------------------
    # Validadores independientes sobre un lexema (sin necesitar un Token)
    # ------------------------------------------------------------------
    @staticmethod
    def lexeme_is_arithmetic(lexeme: str) -> bool:
        return lexeme in Token.ARITHMETIC_LEXEMES

    @staticmethod
    def lexeme_is_comparison(lexeme: str) -> bool:
        return lexeme in Token.COMPARISON_LEXEMES

    @staticmethod
    def lexeme_is_logical(lexeme: str) -> bool:
        return lexeme in Token.LOGICAL_LEXEMES

    @staticmethod
    def lexeme_is_delimiter(lexeme: str) -> bool:
        return lexeme in Token.DELIMITER_LEXEMES

    @staticmethod
    def lexeme_is_grouping(lexeme: str) -> bool:
        return lexeme in Token.GROUPING_LEXEMES

    @staticmethod
    def lexeme_is_closing_keyword(lexeme: str) -> bool:
        return lexeme in Token.CLOSING_LEXEMES

    # ------------------------------------------------------------------
    # Clasificación general
    # ------------------------------------------------------------------
    def category(self) -> str:
        if self.is_arithmetic_operator():
            return "operador aritmético"
        if self.is_comparison_operator():
            return "operador de comparación"
        if self.is_logical_operator():
            return "operador lógico"
        if self.is_delimiter():
            return "delimitador"
        if self.is_grouping():
            return "agrupación"
        if self.is_closing_keyword():
            return "palabra clave de cierre"
        if self.is_comment():
            return "comentario"
        return "otro"

    def __repr__(self) -> str:
        return (f"Token({self.type.name}, {self.lexeme!r}, {self.literal!r}, "
                f"línea={self.line}, col={self.column})")

    __str__ = __repr__
