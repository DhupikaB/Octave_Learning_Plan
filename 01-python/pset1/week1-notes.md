# CS50P Week 1: Conditionals

My notes from the Lecture 1 videos, then Problem Set 1 and what each problem taught me.
Lecture: https://cs50.harvard.edu/python/weeks/1/

## 1. Comparison operators

A comparison gives back a **bool**: `True` or `False`.

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `>` | greater than | `5 > 3` | `True` |
| `>=` | greater than or equal to | `3 >= 3` | `True` |
| `<` | less than | `5 < 3` | `False` |
| `<=` | less than or equal to | `2 <= 3` | `True` |
| `==` | equal to | `"a" == "a"` | `True` |
| `!=` | not equal to | `"a" != "b"` | `True` |

Remember: `=` **stores** a value in a variable, and `==` **compares** two values.

Python lets you chain comparisons, which reads like maths:

```python
hours = 7.5
print(7 <= hours <= 8)   # True, same as 7 <= hours and hours <= 8
```

## 2. if, elif and else

### Separate ifs: every condition is checked

```python
x = 1
y = 2

if x < y:
    print("x is less than y")
if x > y:
    print("x is greater than y")
if x == y:
    print("x is equal to y")
```

All three `if` lines run their check, whatever the result. Only one of them can be true, so two checks are wasted.

### elif: stop at the first true condition

```python
if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
elif x == y:
    print("x is equal to y")
```

`elif` means "else if". As soon as one condition is true, Python runs that block and skips the rest. Here the first check is true, so the other two are never checked.

### else: when nothing above was true

```python
if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")
```

If `x` is not less and not greater, it must be equal, so we don't need a third question. `else` has no condition.

## 3. or and and

- `or` is true if **at least one** side is true.
- `and` is true only if **both** sides are true.

```python
score = 85

if score >= 90 and score <= 100:
    print("Grade: A")
elif score >= 80 and score < 90:
    print("Grade: B")
else:
    print("Grade: below B")
```

```python
if x < y or x > y:
    print("x is not equal to y")
else:
    print("x is equal to y")
```

The shortest version is usually best: `if x != y:` says the same thing as `x < y or x > y`.

### in: is it one of these?

Instead of many `or`s, check whether a value is in a list:

```python
answer = "42"
if answer in ["42", "forty-two", "forty two"]:
    print("Yes")
```

## 4. Functions that return a bool

`%` is the **modulo** operator. It gives the remainder after division, so `n % 2 == 0` means `n` is even.

The long way:

```python
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
```

Shorter, on one line (a **conditional expression**):

```python
def is_even(n):
    return True if n % 2 == 0 else False
```

Shortest: `n % 2 == 0` is already `True` or `False`, so just return it:

```python
def is_even(n):
    return n % 2 == 0
```

Using it:

```python
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


main()
```

**Note:** a function name can't have a dash, because Python reads `is-even` as `is` minus `even`. Use an underscore: `is_even`.

## 5. match (like switch in other languages)

`match` compares one value against several `case`s and runs the first one that fits.

```python
name = input("What's your name? ")

match name:
    case "Harry":
        print("Gryffindor")
    case "Hermione":
        print("Gryffindor")
    case "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")
```

- `case _:` is the **default**: it matches anything that the cases above didn't. Write it as an underscore on its own.
- To give several values the same result, join them with `|` (which means "or" here):

```python
match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")
```

## 6. Problem Set 1

Instructions: https://cs50.harvard.edu/python/psets/1/

| Problem | File | Ideas it uses |
| --- | --- | --- |
| Deep Thought | `deep.py` | `in` with a list, `strip()`, `lower()` |
| Home Federal Savings Bank | `bank.py` | `if` / `elif` / `else`, `startswith()` |
| File Extensions | `extensions.py` | `match`, `case _`, `endswith()` or `rsplit()` |
| Math Interpreter | `interpreter.py` | `split()`, `int()`, `match`, `:.1f` formatting |
| Meal Time | `meal.py` | your own `convert` function, `split(":")`, chained comparisons, `if __name__ == "__main__"` |

Run one from the course folder, for example: `python 01-python\pset1\meal.py`

### What I did well

- `bank.py` uses `.strip().lower()` so spaces and capital letters don't matter, then `elif`, so only one amount prints.
- `interpreter.py` splits `x y z` into three variables in one line and prints with `:.1f`.
- `meal.py` uses `map(int, ...)` to turn both parts of the time into numbers, chained comparisons such as `7 <= hours <= 8`, and the `if __name__ == "__main__":` line that CS50 asks for.

### Mistakes I made and fixed, and what I learned

1. **Deep Thought didn't ignore capital letters.** `Forty-Two` printed `No`, but the problem says the check is case-insensitive. **Lesson:** when a problem says "case-insensitively", add `.lower()` to the input.
2. **File Extensions crashed on some names.** `noextension` (no dot) and `my.file.zip` (two dots) both gave a `ValueError`, because `split(".")` doesn't make exactly two parts. **Lesson:** think about unusual input. `filename.endswith(".pdf")` handles these names, and also checks for the dot, so a name like `pdf` isn't mistaken for a PDF.
3. **Two media types were wrong.** `.pdf` should be `application/pdf` and `.txt` should be `text/plain`. **Lesson:** copy output values exactly from the problem, because `check50` compares them letter by letter.

### Expected results

| Program | Input | Output |
| --- | --- | --- |
| Deep Thought | `42`, `Forty-Two` or `forty two` | `Yes` |
| Deep Thought | `50` | `No` |
| Bank | `Hello, Newman` | `$0` |
| Bank | `How you doing?` | `$20` |
| Bank | `What's happening?` | `$100` |
| File Extensions | `happy.jpg` | `image/jpeg` |
| File Extensions | `document.PDF` | `application/pdf` |
| File Extensions | `plain.txt` | `text/plain` |
| File Extensions | `noextension` | `application/octet-stream` |
| Math Interpreter | `1 + 1` | `2.0` |
| Math Interpreter | `50 / 5` | `10.0` |
| Meal Time | `7:30` | `breakfast time` |
| Meal Time | `12:42` | `lunch time` |
| Meal Time | `18:32` | `dinner time` |
| Meal Time | `11:11` | (nothing) |
