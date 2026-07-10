from lark import Lark, Transformer

a_grammer = """
  ?start: block

  block: statement*

  ?statement: assign_stmt | print_stmt | if_stmt | while_stmt

  assign_stmt: NAME "is" expr
  print_stmt: "say" expr
  if_stmt: "if" expr "{" block "}" ("else" "{" block "}")?
  while_stmt: "asLongAs" expr "{" block "}"

  ?expr: arith_expr (COMP_OP arith_expr)*

  COMP_OP: "equals" | "> or =" | "< or =" | ">" | "<" | "notEquals"

  ADD_OP: "+" | "-"

  MUL_OP: "*" | "/" | "%" 

  LOG_OP: "and" | "or"

  ?bool_expr: arith_expr COMP_OP arith_expr 

  ?arith_expr: factor (ADD_OP factor)*

  ?factor: term (MUL_OP term)*

  ?term: NUMBER -> num | NAME -> var | STRING -> str | "(" expr ")"

  %import common.CNAME -> NAME
  %import common.INT -> NUMBER
  %import common.ESCAPED_STRING -> STRING
  %import common.WS
  %ignore WS
"""

parser = Lark(a_grammer, start="start", parser="earley")

class Environment:
  def __init__(self):
    self.variables = {}
  
  def set(self, name, value):
    self.variables[name] = value

  def get(self, name):
    if name in self.variables:
      return self.variables[name]
    else:
      raise f"Variable {name} is not defined"
    
class Interpreter:
  def __init__(self):
    self.env = Environment()
  
  def eval_expr(self, node):
    if hasattr(node, 'type'):
      if type == "NUMBER": return int(node.value)
      elif type == "STRING": return node.value.strip('"')
      elif type == "NAME": return self.env.get(node.value)

    if node.data == 'num': return int(node.children[0].value)
    elif node.data == 'str': return node.children[0].value.strip('"')
    elif node.data == 'var': return self.env.get(node.children[0].value)

    # print(node.data)

    if(node.data == "arith_expr"):
      left = self.eval_expr(node.children[0])
      op = node.children[1]
      right = self.eval_expr(node.children[2])
      if op == "+": return left + right
      elif op == "-": return left - right
    
    if(node.data == "expr"):
      left = self.eval_expr(node.children[0])
      op = node.children[1]
      right = self.eval_expr(node.children[2])

      if(op == "equals"): return left == right
      elif(op == "> or ="): return left >= right
      elif(op == "< or ="): return left <= right
      elif(op == ">"): return left > right
      elif(op == "<"): return left < right
      elif(op == "notEquals"): return left != right

    if(node.data == "factor"):
      left = self.eval_expr(node.children[0])
      op = node.children[1]
      right = self.eval_expr(node.children[2])

      if(op == "*"): return left * right
      elif(op == "/"): return left / right
      elif(op == "%"): return left % right

    # print("Type not detected")



  def execute(self, tree):
    # print(tree)
    if(tree.data == 'print_stmt'):
      print(self.eval_expr(tree.children[0]))
    elif tree.data == 'assign_stmt':
      print(self.eval_expr(tree.children[0]))
    elif tree.data == 'while_stmt':
      while self.evel_expr(tree.children[0]):
        self.execute(tree.children[1])

    for stmt in tree.children:
      # print(stmt, "\n")
      # print(stmt.data, "\n")
      if stmt.data == 'assign_stmt':
        var_name = stmt.children[0].value
        value = self.eval_expr(stmt.children[1])
        self.env.set(var_name, value)
      elif stmt.data == 'print_stmt':
        print(self.eval_expr(stmt.children[0]))
      elif stmt.data == 'if_stmt':
        if(len(stmt.children) == 2):
          if self.eval_expr(stmt.children[0]): 
            self.execute(stmt.children[1])
        else:
          if self.eval_expr(stmt.children[0]):
            self.execute(stmt.children[1])
          else:
            self.execute(stmt.children[2])
      elif stmt.data == 'while_stmt':
        while self.eval_expr(stmt.children[0]):
          self.execute(stmt.children[1])

import sys

if __name__ == "__main__":
  if len(sys.argv) < 2:
    print("Usable: python3 interpreter.py <script.a>")
  else: 
    code = 0
    with open(sys.argv[1]) as file:
      code = file.read()
    
    ast_tree = parser.parse(code)

    interpreter = Interpreter()
    interpreter.execute(ast_tree)
  