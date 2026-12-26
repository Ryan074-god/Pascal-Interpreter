#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""主程序：读 part10.pas，建树并解释执行，打印符号表。"""

import sys
import os

from lexer import Lexer
from parser import Parser
from interpreter import Interpreter

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


DEFAULT_SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "part10.pas")


def run(path):
    with open(path, encoding="utf-8") as f:
        source = f.read()

    lexer = Lexer(source)
    parser = Parser(lexer)
    tree = parser.parse()

    interpreter = Interpreter(tree)
    interpreter.interpret()

    print("符号表 GLOBAL_SCOPE：")
    for name, value in interpreter.GLOBAL_SCOPE.items():
        print("  %-8s = %s" % (name, value))

    print("\n赋值顺序：")
    for name, value in interpreter.assign_log:
        print("  %s := %s" % (name, value))


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SOURCE
    run(target)
