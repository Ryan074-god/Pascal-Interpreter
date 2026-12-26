# Pascal 子集解释器

用 Python 3 实现的编译原理练习，仅依赖标准库。支持变量声明、嵌套语句块、赋值、括号、一元正负号以及整数和实数运算。

## 运行示例

~~~sh
python main.py
python main.py part10.pas
~~~

两种方式均运行 [part10.pas](part10.pas)，输出符号表与赋值顺序。换成自己的 Pascal 文件路径即可测试其他输入。

例如 `b := 10 * a + 10 * number DIV 4`，当两个变量均为 2 时，先计算乘法和整除，再相加得到 25。下一行 `c := a - - b` 用于检查一元负号，结果为 27。

## 从源码到结果

1. [lexer.py](lexer.py) 将源码分成关键字、标识符、常量和运算符。
2. [parser.py](parser.py) 通过递归下降分析语句与表达式，使用 [ast_nodes.py](ast_nodes.py) 构建语法树。
3. [interpreter.py](interpreter.py) 遍历语法树，计算表达式并记录变量赋值。

当前仅支持 Pascal 的部分语法，不支持通用过程调用或完整的 Pascal 标准库。
