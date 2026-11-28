from typing import List, Any, Optional

from TokenTypes import TokenType
from Token import Token
from error_handler import ErrorHandler

MAX_LONGITUD_ID = 31


class Scanner:
    PALABRAS_RESERVADAS = {
        "var": TokenType.VAR,
        "si": TokenType.SI,
        "sino": TokenType.SINO,
        "mientras": TokenType.MIENTRAS,
        "para": TokenType.PARA,
        "funcion": TokenType.FUNCION,
        "retornar": TokenType.RETORNAR,
        "imprimir": TokenType.IMPRIMIR,
        "verdadero": TokenType.VERDADERO,
        "falso": TokenType.FALSO,
        "nulo": TokenType.NULO,
        "y": TokenType.Y,
        "o": TokenType.O,
    }

    def __init__(self, fuente: str, error_handler: Optional[ErrorHandler] = None):
        self.fuente = fuente
        self.tokens: List[Token] = []
        self.inicio = 0
        self.actual = 0
        self.linea = 1
        self.columna = 1
        self.posicion = 0

        # Posición donde empieza el lexema actual
        self.linea_inicio = 1
        self.col_inicio = 1

        # Inyección del manejador de errores
        self.error_handler = (
            error_handler if error_handler is not None
            else ErrorHandler()
        )

    # ------------------------------------------------------------------
    # Ciclo principal
    # ------------------------------------------------------------------
    def scan_tokens(self) -> List[Token]:
        while not self.is_at_end():
            self.inicio = self.actual
            self.linea_inicio = self.linea
            self.col_inicio = self.columna
            self.scan_token()

        self.tokens.append(
            Token(TokenType.EOF, "", None, self.linea, self.columna, self.actual)
        )
        return self.tokens

    # ------------------------------------------------------------------
    # Utilidades de lectura
    # ------------------------------------------------------------------
    def is_at_end(self) -> bool:
        return self.actual >= len(self.fuente)

    def advance(self) -> str:
        c = self.fuente[self.actual]
        self.actual += 1
        self.columna += 1
        return c

    def match(self, esperado: str) -> bool:
        if self.is_at_end() or self.fuente[self.actual] != esperado:
            return False
        self.advance()
        return True

    def peek(self) -> str:
        return '\0' if self.is_at_end() else self.fuente[self.actual]

    def peek_next(self) -> str:
        if self.actual + 1 >= len(self.fuente):
            return '\0'
        return self.fuente[self.actual + 1]

    def add_token(self, tipo: TokenType, literal: Any = None) -> None:
        lexema = self.fuente[self.inicio:self.actual]
        self.tokens.append(
            Token(tipo, lexema, literal,
                  self.linea_inicio, self.col_inicio, self.inicio)
        )

    # ------------------------------------------------------------------
    # Reconocimiento de tokens
    # ------------------------------------------------------------------
    def scan_token(self):
        c = self.advance()

        if c == '(':
            self.add_token(TokenType.PAREN_IZQ)
        elif c == ')':
            self.add_token(TokenType.PAREN_DER)
        elif c == '{':
            self.add_token(TokenType.LLAVE_IZQ)
        elif c == '}':
            self.add_token(TokenType.LLAVE_DER)
        elif c == '[':
            self.add_token(TokenType.CORCHETE_IZQ)
        elif c == ']':
            self.add_token(TokenType.CORCHETE_DER)
        elif c == ',':
            self.add_token(TokenType.COMA)
        elif c == '.':
            self.add_token(TokenType.PUNTO)
        elif c == ';':
            self.add_token(TokenType.PUNTO_COMA)
        elif c == ':':
            self.add_token(TokenType.DOS_PUNTOS)
        elif c == '=':
            self.add_token(
                TokenType.IGUAL if self.match('=')
                else TokenType.ASIGNACION
            )
        elif c == '!':
            self.add_token(
                TokenType.DIFERENTE if self.match('=')
                else TokenType.NOT
            )
        elif c == '<':
            self.add_token(
                TokenType.MENOR_IGUAL if self.match('=')
                else TokenType.MENOR
            )
        elif c == '>':
            self.add_token(
                TokenType.MAYOR_IGUAL if self.match('=')
                else TokenType.MAYOR
            )
        elif c == '+':
            self.add_token(TokenType.SUMA)
        elif c == '-':
            self.add_token(TokenType.RESTA)
        elif c == '*':
            self.add_token(TokenType.MULTIPLICACION)
        elif c == '/':
            if self.match('/'):
                while self.peek() != '\n' and not self.is_at_end():
                    self.advance()
            else:
                self.add_token(TokenType.DIVISION)
        elif c == '%':
            self.add_token(TokenType.MODULO)
        elif c in ' \t\r':
            pass
        elif c == '\n':
            self.add_token(TokenType.NUEVA_LINEA)
            self.linea += 1
            self.columna = 1
        elif c == '"':
            self.string()
        elif c.isdigit():
            self.number()
        elif c.isalpha() or c == '_':
            self.identifier()
        else:
            # En lugar de lanzar una excepción,
            # se reporta al error_handler
            col_error = max(1, self.columna - 1)
            self.error_handler.report_unknown_char(
                c,
                self.linea,
                col_error,
                self.inicio
            )

    def string(self):
        # 1. Capturar la posición exacta de la comilla de apertura (")
        linea_inicio = self.linea
        col_inicio = max(1, self.columna - 1)
        pos_inicio = self.inicio

        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.advance()
                self.linea += 1
                self.columna = 1
            else:
                self.advance()

        if self.is_at_end():
            # Pasamos la línea y columna donde se abrió la cadena
            self.error_handler.report_unterminated_string(
                linea=linea_inicio,
                columna=col_inicio,
                posicion=pos_inicio
            )
            return

        self.advance()  # comilla de cierre
        value = self.fuente[self.inicio + 1:self.actual - 1]
        self.add_token(TokenType.CADENA, value)

    def number(self):
        while self.peek().isdigit():
            self.advance()

        if self.peek() == '.' and self.peek_next().isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()

        # Un número seguido de letras (p. ej. 12abc) es un número mal formado
        if self.peek().isalpha() or self.peek() == '_':
            while self.peek().isalnum() or self.peek() == '_':
                self.advance()
            lexema = self.fuente[self.inicio:self.actual]
            self.error_handler.report_invalid_number(
                lexema, self.linea_inicio, self.col_inicio, self.inicio
            )
            return

        lexema = self.fuente[self.inicio:self.actual]
        valor = float(lexema) if '.' in lexema else int(lexema)
        self.add_token(TokenType.NUMERO, valor)

    def identifier(self):
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()

        texto = self.fuente[self.inicio:self.actual]

        if len(texto) > MAX_LONGITUD_ID:
            self.error_handler.report_long_identifier(
                texto, self.linea_inicio, self.col_inicio,
                self.inicio, MAX_LONGITUD_ID
            )

        tipo = self.PALABRAS_RESERVADAS.get(texto, TokenType.IDENTIFICADOR)
        self.add_token(tipo)
