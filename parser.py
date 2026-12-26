#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""递归下降语法分析：按文法把记号流组织成语法树。"""

from lexer import (
    Lexer, Token,
    INTEGER, REAL, PLUS, MINUS, MUL, INTEGER_DIV, FLOAT_DIV,
    LPAREN, RPAREN, SEMI, COLON, COMMA, DOT, ASSIGN,
    PROGRAM, VAR, BEGIN, END, ID, INTEGER_CONST, REAL_CONST, EOF,
)
from ast_nodes import (
    Program, Block, Compound, VarDecl, Type, Var, NoOp, Assign, BinOp, UnaryOp, Num,
)


class Parser(object):
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()

    def error(self, expected=None):
        tok = self.current_token
        msg = "语法错误：第 %d 行第 %d 列遇到 %r" % (tok.lineno, tok.column, tok.value)
        if expected:
            msg += "，期望 %s" % expected
        raise Exception(msg)

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            self.error(token_type)

    # ---------- 文法规则 ----------
    def program(self):
        self.eat(PROGRAM)
        var_node = self.variable()
        prog_name = var_node.value
        self.eat(SEMI)
        block_node = self.block()
        self.eat(DOT)
        return Program(prog_name, block_node)

    def block(self):
        decls = self.declarations()
        compound = self.compound_statement()
        return Block(decls, compound)

    def declarations(self):
        decls = []
        if self.current_token.type == VAR:
            self.eat(VAR)
            while self.current_token.type == ID:
                decls.extend(self.variable_declaration())
                self.eat(SEMI)
        return decls          # empty 分支：没有 VAR 段时返回空列表

    def variable_declaration(self):
        nodes = [Var(self.current_token)]
        self.eat(ID)
        while self.current_token.type == COMMA:
            self.eat(COMMA)
            nodes.append(Var(self.current_token))
            self.eat(ID)
        self.eat(COLON)
        type_node = self.type_spec()
        return [VarDecl(n, type_node) for n in nodes]

    def type_spec(self):
        token = self.current_token
        if token.type == INTEGER:
            self.eat(INTEGER)
        elif token.type == REAL:
            self.eat(REAL)
        else:
            self.error("INTEGER 或 REAL")
        return Type(token)

    def compound_statement(self):
        self.eat(BEGIN)
        nodes = self.statement_list()
        self.eat(END)
        return Compound(nodes)

    def statement_list(self):
        node = self.statement()
        results = [node]
        while self.current_token.type == SEMI:
            self.eat(SEMI)
            results.append(self.statement())
        return results

    def statement(self):
        if self.current_token.type == BEGIN:
            return self.compound_statement()
        if self.current_token.type == ID:
            return self.assignment_statement()
        return self.empty()

    def assignment_statement(self):
        left = self.variable()
        token = self.current_token
        self.eat(ASSIGN)
        right = self.expr()
        return Assign(left, token, right)

    def empty(self):
        return NoOp()

    # ---------- 表达式 ----------
    def expr(self):
        node = self.term()
        while self.current_token.type in (PLUS, MINUS):
            token = self.current_token
            if token.type == PLUS:
                self.eat(PLUS)
            else:
                self.eat(MINUS)
            node = BinOp(left=node, op=token, right=self.term())
        return node

    def term(self):
        node = self.factor()
        while self.current_token.type in (MUL, INTEGER_DIV, FLOAT_DIV):
            token = self.current_token
            if token.type == MUL:
                self.eat(MUL)
            elif token.type == INTEGER_DIV:
                self.eat(INTEGER_DIV)
            else:
                self.eat(FLOAT_DIV)
            node = BinOp(left=node, op=token, right=self.factor())
        return node

    def factor(self):
        token = self.current_token
        if token.type == PLUS:
            self.eat(PLUS)
            return UnaryOp(token, self.factor())
        if token.type == MINUS:
            self.eat(MINUS)
            return UnaryOp(token, self.factor())
        if token.type == INTEGER_CONST:
            self.eat(INTEGER_CONST)
            return Num(token)
        if token.type == REAL_CONST:
            self.eat(REAL_CONST)
            return Num(token)
        if token.type == LPAREN:
            self.eat(LPAREN)
            node = self.expr()
            self.eat(RPAREN)
            return node
        return self.variable()

    def variable(self):
        node = Var(self.current_token)
        self.eat(ID)
        return node

    def parse(self):
        tree = self.program()
        if self.current_token.type != EOF:
            self.error("文件结束")
        return tree
