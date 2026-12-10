# A#

A small interpreted programming language with an interpreter written in Python. A# supports variables, arithmetic and relational operators, printing, conditionals, and loops, using a simple English-like syntax.

## About the Language

### Syntax at a glance

| Concept          | Typical language       | In A#                 |
| ---------------- | ---------------------- | --------------------- |
| Assignment       | `x = 5`                | `x is 5`              |
| Print            | `print("hello")`       | `say "hello"`         |
| While loop       | `while (x < 10)`       | `asLongAs (x < 10)`   |
| If statement     | `if (x > 5)`           | `if (x > 5)` (same)   |
| Equal to         | `x == 5`               | `x equals 5`          |
| Not equal to     | `x != 5`               | `x notEquals 5`       |
| Less or equal    | `x <= 5`               | `x < or = 5`          |
| Greater or equal | `x >= 5`               | `x > or = 5`          |

A also supports all arithmetic operators (`+`, `-`, `*`, `/`, `%`) and all relational operators (`==`, `!=`, `<`, `>`, `<=`, `>=`).

### Example

```
x is 1
asLongAs (x < or = 5) {
    if (x > 3) {
        say "big"
    }
    x is x + 1
}
say "done"
```

### How the interpreter works

1. **Parsing.** The interpreter uses [Lark](https://github.com/lark-parser/lark) with the Earley parser to read the contents of a `.a` file and turn it into a tree. The grammar defines blocks, assignments, print statements, and control statements (`if` and `asLongAs`), along with arithmetic and relational expressions.
2. **Environment.** The interpreter keeps an environment that creates and stores variables, so later statements can read and update values assigned earlier.
3. **Evaluation.** The interpreter walks the tree from the top. For compound expressions, it calls itself recursively on each child node, evaluates the smaller expressions first, and combines their results.

## Try it yourself

**Requirements:** Python 3.8 or newer and `pip`.

**1. Install the dependency**

Windows:
```
pip install lark
```

macOS / Linux:
```
pip3 install lark
```

## Option 1: Download Only the Interpreter

Use this option if you only want to run your own `.a` programs.

**2. Download the interpreter**

Windows (PowerShell):
```
Invoke-WebRequest -Uri https://raw.githubusercontent.com/amulyaMasuna/A-Sharp/main/interpreter.py -OutFile interpreter.py
```

macOS / Linux:
```
curl -O https://raw.githubusercontent.com/amulyaMasuna/A-Sharp/main/interpreter.py
```

## Option 2: Clone the Entire Repository

Use this option to get the interpreter along with the sample programs.

**1. Clone the repository**

The Git commands are the same on every operating system. On Windows, run them in Git Bash.

```
git clone https://github.com/amulyaMasuna/A-Sharp.git
cd A-Sharp
```

**3. Run a program**

Create a file named `hello.a` containing:

```
say "Hello, World!"
```

Then run it.

Windows:
```
python interpreter.py hello.a
```

macOS / Linux:
```
python3 interpreter.py hello.a
```

## Contributing

Suggestions, issues, and pull requests are welcome.
