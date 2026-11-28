from typing import Any, List

from Token import Token
from TokenTypes import TokenType, PALABRAS_CLAVE


class Scanner:
    def __init__(self, fuente: str):
        self.fuente = fuente
        self.tokens: List[Token] = []
        self.errores: List[str] = []
        self.inicio = 0
        self.actual = 0
        self.linea = 1
        self.columna = 1
        self.col_inicio = 1
        self.linea_inicio = 1

    # ------------------------------------------------------------------
    # Ciclo principal
    # ------------------------------------------------------------------
    def scan_tokens(self) -> List[Token]:
        while not self.is_at_end():
            self.inicio = self.actual
            self.linea_inicio = self.linea
            self.col_inicio = self.columna
            self.scan_token()
        self.tokens.append(Token(TokenType.EOF, "", None, self.linea, self.columna))
        return self.tokens

    # ------------------------------------------------------------------
    # Utilidades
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
            Token(tipo, lexema, literal, self.linea_inicio, self.col_inicio)
        )

    # ------------------------------------------------------------------
    # Reconocimiento
    # ------------------------------------------------------------------
    def scan_token(self) -> None:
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
        elif c == '+':
            self.add_token(TokenType.SUMA)
        elif c == '-':
            self.add_token(TokenType.RESTA)
        elif c == '*':
            self.add_token(TokenType.MULTIPLICACION)
        elif c == '%':
            self.add_token(TokenType.MODULO)
        elif c == '=':
            self.add_token(TokenType.IGUAL if self.match('=') else TokenType.ASIGNACION)
        elif c == '!':
            self.add_token(TokenType.DIFERENTE if self.match('=') else TokenType.NOT)
        elif c == '<':
            self.add_token(TokenType.MENOR_IGUAL if self.match('=') else TokenType.MENOR)
        elif c == '>':
            self.add_token(TokenType.MAYOR_IGUAL if self.match('=') else TokenType.MAYOR)
        elif c == '/':
            if self.match('/'):
                while self.peek() != '\n' and not self.is_at_end():
                    self.advance()
                self.add_token(TokenType.COMENTARIO)
            else:
                self.add_token(TokenType.DIVISION)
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
            self.errores.append(
                f"Línea {self.linea_inicio}, columna {self.col_inicio}: "
                f"carácter inesperado {c!r}"
            )

    def string(self) -> None:
        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.advance()
                self.linea += 1
                self.columna = 1
            else:
                self.advance()

        if self.is_at_end():
            self.errores.append(
                f"Línea {self.linea_inicio}, columna {self.col_inicio}: "
                f"cadena sin terminar"
            )
            return

        self.advance()  # comilla de cierre
        self.add_token(TokenType.CADENA, self.fuente[self.inicio + 1:self.actual - 1])

    def number(self) -> None:
        while self.peek().isdigit():
            self.advance()
        if self.peek() == '.' and self.peek_next().isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()
        lexema = self.fuente[self.inicio:self.actual]
        self.add_token(TokenType.NUMERO, float(lexema) if '.' in lexema else int(lexema))

    def identifier(self) -> None:
        # '_' permitido: así se reconocen fin_si, fin_mientras, etc.
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()
        texto = self.fuente[self.inicio:self.actual]
        self.add_token(PALABRAS_CLAVE.get(texto, TokenType.ID))
