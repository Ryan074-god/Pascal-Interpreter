#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""解释执行：访问者遍历语法树，读写符号表。"""

from lexer import PLUS, MINUS, MUL, INTEGER_DIV, FLOAT_DIV


class NodeVisitor(object):
    def visit(self, node):
        method = "visit_" + type(node).__name__
        visitor = getattr(self, method, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        raise Exception("没有为 %s 写访问方法" % type(node).__name__)


class Interpreter(NodeVisitor):
    def __init__(self, tree):
        self.tree = tree
        self.GLOBAL_SCOPE = {}        # 符号表：变量名 -> 值
        self.assign_log = []          # 记录赋值顺序，便于报告里说明执行流程

    def interpret(self):
        return self.visit(self.tree)

    def visit_Program(self, node):
        self.visit(node.block)

    def visit_Block(self, node):
        for decl in node.declarations:
            self.visit(decl)
        self.visit(node.compound_statement)

    def visit_Compound(self, node):
        for child in node.children:
            self.visit(child)

    def visit_VarDecl(self, node):
        # 声明只描述变量存在与类型，运行时不做动作
        pass

    def visit_Var(self, node):
        name = node.value
        if name not in self.GLOBAL_SCOPE:
            raise KeyError("变量 %r 还没有被赋值，无法读取" % name)
        return self.GLOBAL_SCOPE[name]

    def visit_Assign(self, node):
        name = node.left.value
        value = self.visit(node.right)
        self.GLOBAL_SCOPE[name] = value
        self.assign_log.append((name, value))
        return value

    def visit_NoOp(self, node):
        pass

    def visit_Num(self, node):
        return node.value

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        op = node.op.type
        if op == PLUS:
            return left + right
        if op == MINUS:
            return left - right
        if op == MUL:
            return left * right
        if op == INTEGER_DIV:
            return left // right      # DIV 是整除
        if op == FLOAT_DIV:
            return left / right       # / 是浮点除
        raise Exception("未知二元运算符 %s" % op)

    def visit_UnaryOp(self, node):
        op = node.op.type
        value = self.visit(node.expr)
        if op == PLUS:
            return +value
        if op == MINUS:
            return -value
        raise Exception("未知一元运算符 %s" % op)
