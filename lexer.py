#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""词法分析：把 Pascal 源程序切成记号流。"""

INTEGER = "INTEGER"
REAL = "REAL"
PLUS, MINUS, MUL, INTEGER_DIV, FLOAT_DIV = "PLUS", "MINUS", "MUL", "INTEGER_DIV", "FLOAT_DIV"
LPAREN, RPAREN, SEMI, COLON, COMMA, DOT = "LPAREN", "RPAREN", "SEMI", "COLON", "COMMA", "DOT"
ASSIGN = "ASSIGN"
PROGRAM, VAR, BEGIN, END = "PROGRAM", "VAR", "BEGIN", "END"
ID, INTEGER_CONST, REAL_CONST, EOF = "ID", "INTEGER_CONST", "REAL_CONST", "EOF"

RESERVED = {
    "PROGRAM": PROGRAM,
    "VAR": VAR,
    "BEGIN": BEGIN,
    "END": END,
    "INTEGER": INTEGER,
    "REAL": REAL,
    "DIV": INTEGER_DIV,
}

SINGLE = {
    "+": PLUS, "-": MINUS, "*": MUL, "/": FLOAT_DIV,
    "(": LPAREN, ")": RPAREN, ";": SEMI, ":": COLON, ",": COMMA, ".": DOT,
}


class Token(object):
    def __init__(self, type_, value, lineno, column):
        self.type = type_
        self.value = value
        self.lineno = lineno
        self.column = column

    def __str__(self):
        return "Token(%s, %r)" % (self.type, self.value)

    __repr__ = __str__


class Lexer(object):
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.lineno = 1
        self.column = 1
        self.current_char = self.text[0] if self.text else None

    def error(self):
        raise Exception("词法错误：第 %d 行第 %d 列出现非法字符 %r"
                        % (self.lineno, self.column, self.current_char))

    def advance(self):
        if self.current_char == "\n":
            self.lineno += 1
            self.column = 1
        else:
            self.column += 1
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def skip_comment(self):
        """跳过 { ... } 注释，注释不产生记号。"""
        while self.current_char is not None and self.current_char != "}":
            self.advance()
        if self.current_char is None:
            raise Exception("词法错误：第 %d 行注释缺少闭合的 }" % self.lineno)
        self.advance()

    def _number(self):
        line, col = self.lineno, self.column
        digits = ""
        while self.current_char is not None and self.current_char.isdigit():
            digits += self.current_char
            self.advance()
        if self.current_char != ".":
            return Token(INTEGER_CONST, int(digits), line, col)
        digits += "."
        self.advance()
        while self.current_char is not None and self.current_char.isdigit():
            digits += self.current_char
            self.advance()
        return Token(REAL_CONST, float(digits), line, col)

    def _identifier(self):
        line, col = self.lineno, self.column
        name = ""
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == "_"):
            name += self.current_char
            self.advance()
        upper = name.upper()
        if upper in RESERVED:
            return Token(RESERVED[upper], upper, line, col)
        return Token(ID, name, line, col)

    def get_next_token(self):
        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue
            if self.current_char == "{":
                self.skip_comment()
                continue
            if self.current_char.isdigit():
                return self._number()
            if self.current_char.isalpha():
                return self._identifier()

            line, col = self.lineno, self.column
            if self.text[self.pos:self.pos + 2] == ":=":
                self.advance()
                self.advance()
                return Token(ASSIGN, ":=", line, col)
            if self.current_char in SINGLE:
                ch = self.current_char
                self.advance()
                return Token(SINGLE[ch], ch, line, col)
            self.error()
        return Token(EOF, None, self.lineno, self.column)
