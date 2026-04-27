# KickScript

**Note:** AI helped me write this README and helped me explain some parts of the project more clearly.

KickScript is a small soccer-themed interpreted programming language I made for my Programming Languages final project.[file:338][file:339]  
It supports basic programming features like variables, input/output, if/else, loops, string reversing, palindrome checking, even-number checking, and file reading.

## How to run it

Make sure you have Python installed and open a terminal in the project folder where `kickscript.py` is saved.

Run a program like this:

```bash
python kickscript.py examples/helloworld.txt
```

Other examples:

```bash
python kickscript.py examples/reverse_string.txt
python kickscript.py examples/is_even.txt
python kickscript.py examples/is_palindrome.txt
python kickscript.py examples/multiply.txt
python kickscript.py examples/cat.txt
python kickscript.py examples/repeater.txt
```

If the program uses `RECIEVE`, it will wait for input in the terminal.

## What KickScript does

KickScript is an interpreted language, which means the Python program reads a KickScript file line by line and executes each command directly.[web:467]  
It uses simple tokenizing by splitting each line into parts, then checking the first word to decide what command to run, which is a basic version of lexing and parsing concepts from class.[web:464][web:466]

Variables are stored in a Python dictionary called `variables`, and the interpreter keeps track of which line it is currently on using `currentLine`.  
That lets the language support normal commands, conditionals, and loops.

## Commands

| Command | Description |
|--------|-------------|
| `COMMENTARY` | Comment line, ignored by the interpreter. |
| `SCOREBOARD` | Print text or variable values. |
| `RECIEVE var` | Get user input and store it in a variable. |
| `PASS var value` | Store a value in a variable. |
| `SHOOT a b result` | Multiply two values and store the result. |
| `KICKOFF var` | Start an if block based on whether a variable is true or false. |
| `HALFTIME` | Else block. |
| `WHISTLE` | End of an if/else block or loop block. |
| `DRILL var` | Start a counted loop using a variable as the counter. |
| `BACKHEEL src dest` | Reverse a string and store it in another variable. |
| `TACKLE numVar destVar` | Check if a number is even, store `1` if true and `0` if false. |
| `BICYCLEKICK src dest` | Check if a string is a palindrome, store `1` if true and `0` if false. |
| `REPLAY fileVar` | Open and print the contents of a file. |
| `FULLTIME` | End the program. |

## Example programs

These are the required sample programs for the project.[file:338]

### helloworld.txt

```txt
SCOREBOARD Hello world
FULLTIME
```

Prints hello world.

### reverse_string.txt

```txt
SCOREBOARD Enter text:
RECIEVE word
BACKHEEL word reversed
SCOREBOARD reversed
FULLTIME
```

Gets input from the user, reverses it, and prints it.

### is_even.txt

```txt
SCOREBOARD Enter a number:
RECIEVE number
TACKLE number result
KICKOFF result
SCOREBOARD even
HALFTIME
SCOREBOARD odd
WHISTLE
FULLTIME
```

Checks whether the input number is even or odd.

### is_palindrome.txt

```txt
SCOREBOARD Enter text:
RECIEVE word
BICYCLEKICK word result
KICKOFF result
SCOREBOARD palindrome
HALFTIME
SCOREBOARD not palindrome
WHISTLE
FULLTIME
```

Checks whether the input text is a palindrome.

### multiply.txt

```txt
SCOREBOARD Enter first number:
RECIEVE first
SCOREBOARD Enter second number:
RECIEVE second
SHOOT first second result
SCOREBOARD result
FULLTIME
```

Multiplies two user inputs and prints the result.

### cat.txt

```txt
SCOREBOARD Enter filename:
RECIEVE fileName
REPLAY fileName
FULLTIME
```

Reads and prints the contents of a file.

### repeater.txt

```txt
SCOREBOARD Enter text to repeat:
RECIEVE text
SCOREBOARD Enter number of times:
RECIEVE times
DRILL times
SCOREBOARD text
WHISTLE
FULLTIME
```

Repeats the input text a certain number of times.

## Main concepts used

This project used several ideas from Programming Languages:

- **Interpreter**: the program reads and executes lines directly instead of compiling them first.[web:467]
- **Lexing/tokenizing**: each line is split into parts using spaces.[web:466]
- **Parsing**: the interpreter checks the first token to figure out the command and what structure it belongs to.[web:464]
- **Environment/state**: variables are stored in a dictionary.
- **Control flow**: `KICKOFF`, `HALFTIME`, `DRILL`, and `WHISTLE` control branching and looping.
- **Dynamic typing**: values are converted to `int` or `str` when needed.

## Final note

KickScript is meant to be a small and simple language, but it was a good way to practice the main ideas behind programming language design and interpreters while making something more fun with a soccer theme.[file:338][file:339]