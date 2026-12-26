#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""语法树节点：只负责存数据，不负责计算。"""


class Node(object):
    def visit(self, visitor):
        """按类型名分发：Assign 节点会调用 visitor.visit_Assign。"""
        method = "visit_" + type(self).__name__
        return getattr(visitor, method)(self)


class Program(Node):
    def __init__(self, name, block):
        self.name = name
        self.block = block


class Block(Node):
    def __init__(self, declarations, compound_statement):
        self.declarations = declarations
        self.compound_statement = compound_statement


class Compound(Node):
    """语句序列：compound_statement 解析出来的 children。"""

    def __init__(self, children):
        self.children = children


class VarDecl(Node):
    def __init__(self, var_node, type_node):
        self.var_node = var_node
        self.type_node = type_node


class Type(Node):
    def __init__(self, token):
        self.token = token
        self.value = token.value


class Var(Node):
    def __init__(self, token):
        self.token = token
        self.value = token.value


class NoOp(Node):
    pass


class Assign(Node):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class BinOp(Node):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class UnaryOp(Node):
    def __init__(self, op, expr):
        self.op = op
        self.expr = expr


class Num(Node):
    def __init__(self, token):
        self.token = token
        self.value = token.value
