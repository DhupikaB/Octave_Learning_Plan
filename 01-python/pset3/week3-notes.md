# CS50P Week 3: Exceptions

My notes from the Lecture 3 video, put in order with working code. The section on `raise` explains the part the lecture didn't make clear to me.
Lecture: https://cs50.harvard.edu/python/weeks/3/

## 1. Two kinds of errors

### Syntax errors: I have to fix them

```python
print("hello)
# SyntaxError: unterminated string literal
```

My example leaves out the closing quote on purpose, so Python can't even read the program. No `try` can catch this; I must **fix the code**:

```python
print("hello")
```

### Runtime errors (exceptions): they happen while the program runs

The code is fine, but something goes wrong with the data, for example the user's input.

```python
x = int(input("What's x? "))
print(f"x is {x}")
```

If the user types `cat`:

```
ValueError: invalid literal for int() with base 10: 'cat'
```

`int()` can't turn `"cat"` into a number, so Python **raises** a `ValueError`. These are the errors I can **handle** with `try` and `except`.

## 2. try and except

```python
try:
    x = int(input("What's x? "))
    print(f"x is {x}")
except ValueError:
    print("x is not an integer")
```

- `try:` means "try to run this".
- `except ValueError:` means "if a ValueError happens, run this instead of crashing".
- Don't forget the **colon** after `try` and `except`.

### Good practice: catch only the error I expect

```python
# Bad
try:
    x = int(input("What's x? "))
except:                     # catches EVERY error, even my own typos
    print("x is not an integer")
```

A bare `except:` (or `except Exception:`) catches everything, so it can **hide real bugs**. For example, if I misspell a variable name, I'd see "x is not an integer" instead of the real `NameError`. Catch the **specific** error I expect (`ValueError`), and only around the line that can cause it.

## 3. Keep only the risky line inside try

```python
try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")

print(f"x is {x}")
```

If I type `cat`, this prints "x is not an integer", and then crashes:

```
NameError: name 'x' is not defined
```

**Why:** in `x = int(input(...))` the right side runs first. `int("cat")` fails **before** anything is stored in `x`, so `x` was never created.

## 4. else: runs only if there was no error

```python
try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")
else:
    print(f"x is {x}")
```

| Block | When it runs |
| --- | --- |
| `try` | always tried first |
| `except` | only if the error happened |
| `else` | only if **no** error happened |

Now `print` only runs when `x` really exists.

## 5. Keep asking until the input is valid

Combine `while True` (from Week 2) with `try`:

```python
while True:
    try:
        x = int(input("What's x? "))
    except ValueError:
        print("x is not an integer")
    else:
        break               # valid number, leave the loop

print(f"x is {x}")
```

Indentation matters: `try`, `except` and `else` are all **inside** the `while` loop, at the same level.

A shorter version puts `break` straight after the risky line:

```python
while True:
    try:
        x = int(input("What's x? "))
        break               # only reached if int() worked
    except ValueError:
        print("x is not an integer")

print(f"x is {x}")
```

## 6. pass: do nothing

`pass` means "nothing to do here". Use it when I want to catch the error but stay quiet and just ask again:

```python
while True:
    try:
        x = int(input("What's x? "))
        break
    except ValueError:
        pass                # say nothing, the loop asks again

print(f"x is {x}")
```

## 7. Put it in a function

This is how the lecture finished. It's reusable, and the prompt can be passed in:

```python
def main():
    x = get_int("What's x? ")
    print(f"x is {x}")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))   # return also leaves the loop
        except ValueError:
            pass


main()
```

## 8. raise: making an error on purpose

So far Python raised the errors (for example `int("cat")` raised `ValueError`). With `raise` **my own code** creates an error, when it finds a problem Python wouldn't notice by itself.

### Why would I want an error?

Say a function must get an age between 0 and 120. `int("-5")` works fine, so Python sees no problem. But my program knows −5 is wrong:

```python
def check_age(age):
    if age < 0 or age > 120:
        raise ValueError("age must be between 0 and 120")
    return age
```

`raise ValueError("...")` stops the function **right there** and sends the error back to whoever called it, with my message.

### Who raises and who catches?

The usual pattern:

- the function that **finds** the problem **raises** the error;
- the code that **called** the function **catches** it with `try` / `except` and decides what to do.

```python
def get_age():
    age = int(input("Age: "))           # Python raises ValueError for "cat"
    if age < 0 or age > 120:
        raise ValueError("age must be between 0 and 120")   # I raise it for -5
    return age


def main():
    while True:
        try:
            age = get_age()
            break
        except ValueError as e:         # catches BOTH kinds of ValueError
            print("Try again:", e)
    print(f"You are {age}")


main()
```

Example run:

```
Age: cat
Try again: invalid literal for int() with base 10: 'cat'
Age: -5
Try again: age must be between 0 and 120
Age: 23
You are 23
```

`as e` stores the error, so I can print its message.

**Why not just print a message inside `get_age`?** Because then the function decides what the program does next. With `raise`, `get_age` only says "this is wrong", and the caller chooses whether to ask again, use a default value, or stop. That keeps the function reusable.

### If nobody catches it

If no `try` / `except` catches a raised error, the program stops and shows the error, just like the `int("cat")` crash in section 1.

### A bare raise inside except: pass the same error on

Inside an `except` block, `raise` on its own re-raises **the same** error. Use it when I want to do something (like log a message) but still let the error go up to the caller:

```python
try:
    x = int(input("What's x? "))
except ValueError:
    print("Logging: bad input")
    raise           # the same ValueError carries on up
```

### Common built-in errors I can raise

| Error | Use it when |
| --- | --- |
| `ValueError` | the type is right but the value is wrong (age −5, `int("cat")`) |
| `TypeError` | the type is wrong (passing a list where a number is needed) |
| `ZeroDivisionError` | dividing by zero (Python raises this itself) |
| `KeyError` | a dictionary key doesn't exist |
| `NameError` | a variable doesn't exist (usually a bug to fix, not to catch) |

## 9. Small fixes to my handwritten notes

| I wrote | Correct |
| --- | --- |
| `try` | `try:`, with a colon |
| `x = cat` (the input) | the user types `cat` at the prompt; that gives the ValueError |
| `print(f"x id {x}")` | `print(f"x is {x}")` |
| `while True:` with `try` at the same indentation as `while` | `try`, `except` and `else` go **inside** the loop, indented one level more |
| `raise ?` | explained in section 8 |

## 10. What I learned this week

- Syntax errors must be fixed; runtime errors (exceptions) can be handled.
- `try` / `except ValueError` catches one specific error. Avoid a bare `except:`, because it hides bugs.
- Put only the risky line inside `try`, and use `else` for code that needs the result.
- `while True` + `try` + `break` keeps asking until the input is valid; `pass` stays quiet.
- `raise` creates an error on purpose: the function that finds the problem raises it, and the caller catches it.
