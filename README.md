# KickScript

KickScript is a small soccer‑themed interpreted language I wrote for my Programming Languages final project.[file:338][file:339]  
It runs simple text programs and supports variables, input/output, if/else, counted loops, string tricks (reverse, palindrome), even‑number checks, and reading from files.

The goal was to take the concepts from class (lexing/parsing, interpreters, control flow, environments, etc.) and put them into a tiny language that’s actually fun to play with.

---

## How to run it

Requirements:

- Python 3 installed
- This repo cloned or downloaded

From the project root (where `kickscript.py` lives), run:

```bash
python kickscript.py examples/helloworld.txt
```

All of the sample programs live in the `examples/` folder, so you always call them with the `examples/` prefix, for example:

```bash
python kickscript.py examples/helloworld.txt
python kickscript.py examples/reverse_string.txt
python kickscript.py examples/is_even.txt
python kickscript.py examples/is_palindrome.txt
python kickscript.py examples/multiply.txt
python kickscript.py examples/cat.txt
python kickscript.py examples/repeater.txt
```

If the program uses `RECIEVE`, it will pause and wait for you to type something in the terminal and press Enter.

---

## How it works (short version)

Under the hood, KickScript is a simple line‑oriented interpreter written in Python.[file:338]

**Execution model:**

- The interpreter reads the program file passed as `sys.argv[1]` and splits it into lines.
- `currentLine` acts as the program counter (PC), starting at 0.
- For each line:
  - It strips whitespace and ignores blank lines.
  - It splits the line on spaces. The first token is the **command**; the rest are **arguments**.
- A big `if/elif` chain picks which command implementation to run.
- All variables live in a single Python dictionary called `variables`.
- Some commands just move on; others change `currentLine` to implement **if/else** and **loops**.

That means KickScript is:

- Using **lexing** in a minimal way: `split(" ")` to turn a line into tokens.[web:466][web:470]
- Doing **parsing** with the `if/elif` on the first token plus some scanning to match `KICKOFF/WHISTLE` blocks.[web:464]
- Acting as a direct **interpreter**: it never compiles to another language, it just runs each line as it goes.[web:467]

---

## Commands (cheat sheet)

Here are the main commands KickScript supports and what they do.

### Comments and flow

| Command      | Description |
|-------------|-------------|
| `COMMENTARY` | Comment line. The interpreter ignores any line that starts with `COMMENTARY`. |
| `FULLTIME`   | End the program immediately. Similar to `return` or `exit`. |

### Variables and I/O

All variables are stored in a dictionary called `variables`, mapping string names to values.[file:338]

| Command                         | Description |
|---------------------------------|-------------|
| `RECIEVE var`                   | Read a line of input from the user and store it in `var`. |
| `PASS var value`                | Store a literal value in `var`. The value is taken directly from the third token. |
| `SCOREBOARD ...`                | Print a message to the terminal. Each token after `SCOREBOARD` is printed as either a literal word or, if it matches a variable name, the variable’s value. |

Example:

```txt
PASS name Chloe
SCOREBOARD Hello name
```

Output:

```txt
Hello Chloe
```

### Math and boolean‑ish values

| Command                              | Description |
|--------------------------------------|-------------|
| `SHOOT a b result`                   | Multiply two values and store the result in `result`. Each of `a` and `b` can be a literal number or a variable name whose value is numeric. The interpreter converts both to `int` and multiplies them. |
| (truthiness in `KICKOFF condition`)  | A value is considered true if it’s a non‑zero integer or a non‑empty, non‑"0" string. |

### If / else / end block

KickScript uses soccer terms for `if`, `else`, and `end`.[file:338]

| Command                    | Description |
|---------------------------|-------------|
| `KICKOFF conditionVar`    | Start an if‑block. If `conditionVar` is “true”, run the block. If it’s “false”, skip ahead to either `HALFTIME` (else) or `WHISTLE` (end). |
| `HALFTIME`                | Else‑block marker. Only reached if the `KICKOFF` condition was false and there was a HALFTIME to jump to. The interpreter then runs until `WHISTLE`. |
| `WHISTLE`                 | End of an if/else block **or** end of a loop (shared keyword). |

Semantics:

- For `KICKOFF`:
  - Look up `conditionVar` in `variables`.
  - If it’s an `int`, non‑zero is true; zero is false.
  - Otherwise, treat non‑empty and not `"0"` as true.
  - If false, scan forward line by line, skipping blank lines, until you hit `HALFTIME` or `WHISTLE`, and jump there.
- `HALFTIME` just scans ahead to the matching `WHISTLE` when hit in the “true” branch.

### Loops: DRILL / WHISTLE

Looping is done with another soccer term combo:

| Command             | Description |
|--------------------|-------------|
| `DRILL counterVar` | Start a counted loop. The value of `counterVar` decides how many times the block between DRILL and WHISTLE runs. |
| `WHISTLE`          | When used with DRILL, acts as the loop end: decrements the counter and either jumps back or exits. |

Loop behavior:

- On `DRILL counterVar`:
  - Look up `counterVar` in `variables` and convert it to an `int`.
  - If `count <= 0`, scan forward to the next `WHISTLE` and skip the loop body.
  - If `count > 0`, store:
    - `loopStartState = currentLine` (where the DRILL is)
    - `loopCounterVar = counterVar`
- On `WHISTLE`:
  - If no loop is active (`loopStartState` is `None`), it just acts as the end of an if/else block.
  - If a loop is active:
    - Read `loopCounterVar` again, convert to `int`, and decrement.
    - If the new count is still `> 0`:
      - Store it back in `variables[loopCounterVar]`.
      - Set `currentLine = loopStartState` and `continue` to jump back to DRILL.
    - If the new count is `<= 0`, clear the loop state and fall through.

This gives you a counted loop like:

```txt
PASS n 3
DRILL n
SCOREBOARD hello
WHISTLE
FULLTIME
```

Output:

```txt
hello
hello
hello
```

### String operations

| Command                          | Description |
|----------------------------------|-------------|
| `BACKHEEL srcVar destVar`        | Reverse the string in `srcVar` and store it in `destVar`. Implemented via Python slicing `[::-1]`. |
| `BICYCLEKICK srcVar destVar`     | Check if the string in `srcVar` is a palindrome. Stores `1` in `destVar` if `srcVar == reverse(srcVar)`, else `0`. |

### Even‑number check

| Command                    | Description |
|---------------------------|-------------|
| `TACKLE numVar destVar`   | Check if a number is even. Converts `numVar` to an `int`, and stores `1` in `destVar` if it’s even, `0` if it’s odd. Uses modulo `% 2`. |

### File I/O

| Command              | Description |
|---------------------|-------------|
| `REPLAY fileVar`    | Read an entire text file and print its contents. `fileVar` is the name of a variable whose value is the filename. If it can’t open the file, it prints an error with the line number. |

---

## Example programs

The `examples/` folder has the seven programs required by the assignment.[file:338]

Below are the KickScript versions and a quick explanation of each.

### 1. `helloworld.txt`

```txt
SCOREBOARD Hello world
FULLTIME
```

- Prints “Hello world” and exits.

---

### 2. `reversestring.txt`

```txt
SCOREBOARD Enter text:
RECIEVE word
BACKHEEL word reversed
SCOREBOARD reversed
FULLTIME
```

- Prompts the user for input and stores it in `word`.
- `BACKHEEL` reverses the string into `reversed`.
- `SCOREBOARD reversed` prints the reversed string.

---

### 3. `iseven.txt`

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

- Reads an integer into `number`.
- `TACKLE` sets `result` to `1` if `number` is even, `0` if odd.
- `KICKOFF result` branches based on that flag:
  - If true (1), prints `even`.
  - Else, prints `odd`.

---

### 4. `ispalindrome.txt`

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

- Reads a string into `word`.
- `BICYCLEKICK` checks if `word` equals its reverse and sets `result` to 1 or 0.
- The `KICKOFF/ HALFTIME/ WHISTLE` block prints either `palindrome` or `not palindrome`.

---

### 5. `multiply.txt`

```txt
SCOREBOARD Enter first number:
RECIEVE first
SCOREBOARD Enter second number:
RECIEVE second
SHOOT first second result
SCOREBOARD result
FULLTIME
```

- Reads two numbers as strings.
- `SHOOT first second result` converts them to ints, multiplies, and stores the product in `result`.
- `SCOREBOARD result` prints the numeric product.

---

### 6. `cat.txt`

```txt
SCOREBOARD Enter filename:
RECIEVE fileName
REPLAY fileName
FULLTIME
```

- Reads a filename from the user into `fileName`.
- `REPLAY` opens that file, reads its contents, and prints them.

---

### 7. `repeater.txt`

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

- Reads a string into `text` and a count into `times`.
- `DRILL times` starts a counted loop.
- Inside the loop, `SCOREBOARD text` prints the text once per iteration.
- `WHISTLE` decrements the `times` counter and either loops again or exits.

---

## What I focused on

Conceptually, KickScript is basically a mini version of what we talked about in class:

- **Lexing:** Splitting program lines into tokens (commands and args).
- **Parsing:** Using the command token plus scanning to understand control‑flow structure.
- **Interpreter / environment:** Keeping a dictionary of variables and a program counter, and stepping through the program.
- **Control flow:** Implementing if/else and counted loops using jumps and a loop counter.
- **Dynamic typing:** Letting commands coerce values to `int` or `str` as needed.

It’s not meant to be a full language; it’s more of a playground for trying out these ideas with a soccer flavor.