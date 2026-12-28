# CS50P Week 0: Functions and Variables

My notes from the Lecture 0 videos, then Problem Set 0 and what each problem taught me.
Lecture: https://cs50.harvard.edu/python/weeks/0/

## 1. Functions

A **function** is a named piece of code that does one job. `print` and `input` are built-in functions.

- **Arguments** are the values you pass into a function when you call it: `print("hello")`.
- **Parameters** are the names a function uses for those values when you define it: `def hello(to):`.
- A **side effect** is something a function does that you can see, such as printing to the screen. It is different from a return value.
- A **bug** is a mistake in your code that makes it do the wrong thing.

### Comments and pseudocode

Lines starting with `#` are comments. Python ignores them. Use them to explain *why* the code does something.

**Pseudocode** is writing your plan as comments before writing the code:

```python
# Ask the user for their name
# Say hello to the user
```

### print and input

```python
name = input("What's your name? ")
print("hello,", name)   # a comma adds a space between the arguments automatically
```

`print` has parameters with default values, such as `sep=" "` and `end="\n"`:

```python
print("hello,", end="")   # no new line at the end
print(name)
print("a", "b", sep="-")  # a-b
```

The Python documentation lists the parameters of every built-in function: https://docs.python.org/3/library/functions.html

## 2. Variables

A **variable** stores a value. `=` means **assignment**: put the value on the right into the name on the left. It does not mean "equals".

```python
name = "David"
```

## 3. Strings (str)

A string is text inside quotes.

### Escape character `\`

Use a backslash to put a special character inside a string:

```python
print("hello, \"friend\"")  # hello, "friend"
print("line one\nline two")  # \n is a new line
```

### Format strings (f-strings)

Put `f` before the quotes, and write variables inside `{}`:

```python
print(f"hello, {name}")
```

### String methods

| Method | What it does | Example |
| --- | --- | --- |
| `strip()` | Removes whitespace from the start and end | `"  david  ".strip()` gives `"david"` |
| `capitalize()` | Capitalizes the first letter of the string | `"david malan".capitalize()` gives `"David malan"` |
| `title()` | Capitalizes the first letter of each word | `"david malan".title()` gives `"David Malan"` |
| `split()` | Splits the string on whitespace into a list | `"David Malan".split()` gives `["David", "Malan"]` |
| `lower()` | Makes every letter lowercase | `"HELLO".lower()` gives `"hello"` |
| `replace(a, b)` | Replaces every `a` with `b` | `"a b".replace(" ", "...")` gives `"a...b"` |

Methods can be **chained**:

```python
name = input("What's your name? ").strip().title()
```

A string method returns a **new** string. It never changes the original, because strings cannot be changed in place.

## 4. Numbers

### int

An `int` is a whole number. Operators: `+`, `-`, `*`, `/` (divide), `%` (remainder), and `pow(x, y)` or `x ** y` for powers.

```python
x = int(input("What's x? "))   # input always returns a str, so convert it
y = int(input("What's y? "))
print(x + y)
print(7 % 3)      # 1
print(pow(2, 3))  # 8
```

**Interactive mode:** type `python` in the terminal with no file name to try Python one line at a time. Type `exit()` to leave.

### float

A `float` is a number with a decimal point.

```python
z = 1000 / 3
print(round(z, 2))    # 333.33
print(f"{z:.2f}")     # 333.33, exactly two decimal places
print(f"{1000000:,}") # 1,000,000, with commas
```

Note: two decimal places is `:.2f`, with a dot. `:2f` without the dot sets a minimum width of 2, not 2 decimal places.

`round(number, digits)` rounds to that many digits. With no `digits`, it rounds to the nearest whole number.

## 5. Writing your own functions

```python
def hello(to="world"):   # "world" is the default value of the parameter
    print("hello,", to)


hello()          # hello, world
hello("David")   # hello, David
```

### main

Put your program in a function called `main`, and call it at the bottom of the file. Then you can define your other functions below `main` too.

```python
def main():
    name = input("What's your name? ")
    hello(name)


def hello(to="world"):
    print("hello,", to)


main()
```

### Scope

A variable only exists inside the function where it was created. This is its **scope**. A variable made in `main` cannot be used inside `hello`, so you pass it in as an argument.

### return

`return` sends a value back to the code that called the function. A return value is not the same as printing it.

```python
def square(n):
    return n * n


print(square(3))   # 9
```

## 6. Problem Set 0

Instructions: https://cs50.harvard.edu/python/psets/0/

| Problem | File | Ideas it uses |
| --- | --- | --- |
| Indoor Voice | `indoor.py` | `input`, the `lower()` method |
| Playback Speed | `playback.py` | the `replace()` method |
| Making Faces | `faces.py` | your own function with a parameter and `return`, a `main` function |
| Einstein | `einstein.py` | `int`, `pow()`, f-strings |
| Tip Calculator | `tip.py` | `float`, string methods, `return`, `:.2f` formatting |

Run one from the course folder, for example: `python 01-python\pset0\einstein.py`

### Mistakes I made, and what I learned

1. **I put all five programs in one file.** I defined `main` twice, so the second `main` replaced the first, and three programs never ran. **Lesson:** use one file per program, and each file calls its own `main()` at the bottom.
2. **I printed labels like `Lowercase string:`.** CS50's checker (`check50`) compares the output exactly, so extra words fail. **Lesson:** print exactly what the problem asks for.
3. **In Einstein I used `float()` and 299792458.** The problem says mass is an integer and the speed of light is 300000000. I got `8.98…e+16` instead of `90000000000000000`. **Lesson:** read the problem's rules for types and values. `int` keeps big numbers exact, while a large `float` prints in scientific notation.
4. **Unsaved file.** My code was only in VS Code and not on disk. **Lesson:** press Ctrl+S before running or closing the file.

### Expected results

| Program | Input | Output |
| --- | --- | --- |
| Indoor Voice | `HELLO` | `hello` |
| Playback Speed | `This is CS50` | `This...is...CS50` |
| Making Faces | `Hello :) Goodbye :(` | `Hello 🙂 Goodbye 🙁` |
| Einstein | `1` | `90000000000000000` |
| Tip Calculator | `$50.00` and `15%` | `Leave $7.50` |
