"""Script de pruebas: integración de Scanner + Token + TokenTypes."""
import sys

from Scanner import Scanner
from Token import Token
from TokenTypes import TokenType, PALABRAS_CLAVE

CODIGO_PRUEBA = '''// programa de prueba
var x = 10;
si x >= 5 y x != 20 entonces
    imprimir("ok");
sino
    x = 0;
fin_si
mientras x < 100 o !activo hacer
    x = x * 2 + 1 % 3;
fin_mientras
para i = 0 : 10 hacer
    lista[i] = i / 2 - 1;
fin_para
repetir
    obj.metodo(a, b);
    {  }
fin_repetir
si x == 1 y x <= 2 entonces
fin_si
'''


def probar(nombre: str, condicion: bool, resultados: list) -> None:
    resultados.append(condicion)
    print(f"  [{'OK' if condicion else 'FALLO'}] {nombre}")


def main() -> None:
    print("=== CÓDIGO FUENTE ===")
    print(CODIGO_PRUEBA)

    # 1. Escaneo
    scanner = Scanner(CODIGO_PRUEBA)
    tokens = scanner.scan_tokens()
    visibles = [t for t in tokens if t.type not in (TokenType.NUEVA_LINEA, TokenType.EOF)]

    # 2. Clasificación de cada token con los validadores
    print("=== CLASIFICACIÓN DE TOKENS ===")
    print(f"{'LÍN:COL':<8} {'TIPO':<16} {'LEXEMA':<22} CATEGORÍA")
    for t in visibles:
        print(f"{t.line:>3}:{t.column:<4} {t.type.name:<16} {t.lexeme!r:<22} {t.category()}")

    if scanner.errores:
        print("\nErrores léxicos:")
        for e in scanner.errores:
            print("  -", e)

    # 3. Pruebas automáticas
    r: list = []
    por_lexema = {}
    for t in visibles:
        por_lexema.setdefault(t.lexeme, t)

    print("\n=== PRUEBAS: OPERADORES ===")
    for lex in ["+", "-", "*", "/", "%"]:
        probar(f"'{lex}' es aritmético", por_lexema[lex].is_arithmetic_operator(), r)
    for lex in ["==", "!=", "<", ">=", "<="]:
        probar(f"'{lex}' es de comparación", por_lexema[lex].is_comparison_operator(), r)
    for lex in ["y", "o", "!"]:
        probar(f"'{lex}' es lógico", por_lexema[lex].is_logical_operator(), r)
    for lex in ["+", "==", "y"]:
        probar(f"'{lex}' es operador (general)", por_lexema[lex].is_operator(), r)
    probar("'+' NO es de comparación", not por_lexema["+"].is_comparison_operator(), r)
    probar("'y' NO es aritmético", not por_lexema["y"].is_arithmetic_operator(), r)
    probar("'=' (asignación) NO es operador de comparación",
           not Token(TokenType.ASIGNACION, "=").is_comparison_operator(), r)

    print("\n=== PRUEBAS: DELIMITADORES Y AGRUPACIÓN ===")
    for lex in [",", ".", ";", ":"]:
        probar(f"'{lex}' es delimitador", por_lexema[lex].is_delimiter(), r)
    for lex in ["(", ")", "{", "}", "[", "]"]:
        probar(f"'{lex}' es agrupación", por_lexema[lex].is_grouping(), r)
    probar("'(' es paréntesis", por_lexema["("].is_parenthesis(), r)
    probar("'{' es llave", por_lexema["{"].is_brace(), r)
    probar("'[' es corchete", por_lexema["["].is_bracket(), r)
    probar("';' NO es agrupación", not por_lexema[";"].is_grouping(), r)

    print("\n=== PRUEBAS: PALABRAS CLAVE DE CIERRE ===")
    probar("fin_si", por_lexema["fin_si"].is_end_if(), r)
    probar("fin_mientras", por_lexema["fin_mientras"].is_end_while(), r)
    probar("fin_para", por_lexema["fin_para"].is_end_for(), r)
    probar("fin_repetir", por_lexema["fin_repetir"].is_end_repeat(), r)
    probar("fin_si NO es fin_para", not por_lexema["fin_si"].is_end_for(), r)
    probar("'si' NO es palabra de cierre", not por_lexema["si"].is_closing_keyword(), r)
    for lex in ["fin_si", "fin_mientras", "fin_para", "fin_repetir"]:
        probar(f"{lex} es palabra de cierre", por_lexema[lex].is_closing_keyword(), r)

    print("\n=== PRUEBAS: ESTRUCTURAS DE CONTROL Y OTROS (notas de clase) ===")
    probar("'si' is_if", por_lexema["si"].is_if(), r)
    probar("'sino' is_else", por_lexema["sino"].is_else(), r)
    probar("'mientras' is_while", por_lexema["mientras"].is_while(), r)
    probar("'para' is_for", por_lexema["para"].is_for(), r)
    probar("'repetir' is_repeat", por_lexema["repetir"].is_repeat(), r)
    probar("'x' is_identifier", por_lexema["x"].is_identifier(), r)
    probar("comentario is_comment", visibles[0].is_comment(), r)
    probar("último token is_eof", tokens[-1].is_eof(), r)

    print("\n=== PRUEBAS: REGISTRO EN TokenType / PALABRAS_CLAVE ===")
    esperado = {
        "fin_si": TokenType.FIN_SI,
        "fin_mientras": TokenType.FIN_MIENTRAS,
        "fin_para": TokenType.FIN_PARA,
        "fin_repetir": TokenType.FIN_REPETIR,
    }
    for lex, tipo in esperado.items():
        probar(f"{lex} registrada y vinculada a {tipo.name}",
               PALABRAS_CLAVE.get(lex) == tipo, r)
        probar(f"{lex} es reconocida por el Scanner como {tipo.name}",
               por_lexema[lex].type == tipo, r)

    print("\n=== PRUEBAS: VALIDADORES SOBRE LEXEMAS ===")
    probar("lexema '%' aritmético", Token.lexeme_is_arithmetic("%"), r)
    probar("lexema '>=' comparación", Token.lexeme_is_comparison(">="), r)
    probar("lexema 'o' lógico", Token.lexeme_is_logical("o"), r)
    probar("lexema ':' delimitador", Token.lexeme_is_delimiter(":"), r)
    probar("lexema ']' agrupación", Token.lexeme_is_grouping("]"), r)
    probar("lexema 'fin_repetir' cierre", Token.lexeme_is_closing_keyword("fin_repetir"), r)
    probar("lexema 'fin' NO es cierre", not Token.lexeme_is_closing_keyword("fin"), r)

    probar("sin errores léxicos", not scanner.errores, r)

    # 4. Resumen
    ok = sum(r)
    print(f"\n=== RESUMEN: {ok}/{len(r)} pruebas correctas ===")
    sys.exit(0 if ok == len(r) else 1)


if __name__ == "__main__":
    main()
