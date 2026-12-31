# CS50P Week 2: Loops

My notes from the Lecture 2 videos, then Problem Set 2 and what each problem taught me.
Lecture: https://cs50.harvard.edu/python/weeks/2/

## 1. Why loops

A loop repeats code so I don't have to copy and paste it. This is the version without a loop:

```python
print("meow")
print("meow")
print("meow")
```

It works, but changing it to 100 meows means 100 lines. A loop fixes that.

## 2. while loop

A `while` loop keeps going **as long as its condition is True**.

```python
i = 3
while i != 0:
    print("meow")
    i -= 1          # same as i = i - 1
```

How it runs: i is 3, then 2, then 1, and each time it prints "meow". When i becomes 0, `i != 0` is False and the loop stops.

Counting up is more common:

```python
i = 0
while i < 3:
    print("meow")
    i += 1
```

If I forget `i += 1`, the condition never becomes False and the loop runs forever. Press **Ctrl + C** in the terminal to stop it.

## 3. for loop and range

A `for` loop goes through each item of something, one at a time.

```python
for i in [0, 1, 2]:
    print("meow")
```

`range(n)` gives the numbers 0 up to n - 1, so I don't have to type the list:

```python
for i in range(3):      # i is 0, then 1, then 2
    print("meow")
```

### Use _ when I don't need the counter

If the loop variable isn't used anywhere inside the loop, name it `_`. It tells the reader "this is only for counting".

```python
for _ in range(3):
    print("meow")
```

### A Python shortcut: multiplying a string

```python
print("meow\n" * 3, end="")
```

`"meow\n" * 3` makes `"meow\nmeow\nmeow\n"`. The text already ends with a new line, so `end=""` stops `print` from adding a second one.

## 4. Checking input with while True

`while True` loops forever until I `break` out. It's a good way to keep asking until the user types something valid.

```python
while True:
    n = int(input("What's n? "))
    if n > 0:
        break           # valid, leave the loop

for _ in range(n):
    print("meow")
```

The same idea inside functions, which is how the lecture finished it:

```python
def main():
    number = get_number()
    meow(number)


def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n    # return also leaves the loop


def meow(n):
    for _ in range(n):
        print("meow")


main()
```

## 5. Lists

A list holds many values in order, inside square brackets.

```python
students = ["Hermione", "Harry", "Ron"]

print(students[0])      # Hermione (counting starts at 0)
```

Go through every item with a `for` loop. The loop variable is singular and the list is plural, which reads well:

```python
for student in students:
    print(student)
```

`len()` gives how many items there are:

```python
print(len(students))    # 3
```

Combining `range` and `len` gives the position as well as the item:

```python
for i in range(len(students)):
    print(i + 1, students[i])
# 1 Hermione
# 2 Harry
# 3 Ron
```

An empty list is `[]`, and `.append()` adds to the end:

```python
names = []
names.append("Draco")
```

## 6. Dictionaries (dict)

A dict stores **key: value** pairs. Instead of a position number, I look things up by a key.

```python
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

print(students["Hermione"])     # Gryffindor
```

Looping over a dict gives me its **keys**:

```python
for student in students:
    print(student, students[student], sep=", ")
```

### A list of dicts

Each student can have more than one piece of information:

```python
students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")
```

## 7. None

`None` means **no value at all**. It's different from `0` or `""`. In the example above Draco has no patronus, so his value is `None`.

```python
if student["patronus"] is None:
    print("No patronus")
```

## 8. Nested loops

A loop inside a loop. The inner loop runs fully for **each** turn of the outer loop. The lecture drew Mario blocks:

```python
def print_square(size):
    for i in range(size):          # each row
        for j in range(size):      # each block in that row
            print("#", end="")
        print()                    # new line after the row


print_square(3)
# ###
# ###
# ###
```

The inner loop can be replaced by the string trick from section 3:

```python
def print_square(size):
    for _ in range(size):
        print("#" * size)
```

## 9. Small fixes to my handwritten notes

| I wrote | Correct |
| --- | --- |
| `for student in student:` | `for student in students:` (singular item, plural list) |
| `for i in rang(len())` | `for i in range(len(students)):` |
| `for j in range` | `for j in range(size):` |
| `list = []` | `names = []`. `list` works but hides Python's own `list`, so pick another name |
| `print(dict[key])` | Right. Use a real dict name, e.g. `print(students["Harry"])` |

## 10. Problem Set 2

Spec pages: https://cs50.harvard.edu/python/psets/2/

| Problem | Result | Notes |
| --- | --- | --- |
| camel.py | Correct | All 3 examples give the right snake_case |
| twttr.py | Correct | Twitter → Twttr, punctuation and numbers kept |
| nutrition.py | Almost | Calories right, but the spec says a non-fruit gives **no output** |
| plates.py | Almost | All 6 spec examples right, but punctuation and spaces are accepted |
| coke.py | Needs fixes | `coke()` is never called, wrong coins aren't ignored, output words differ |

### camel.py: correct

`firstName` → `first_name` and `preferredFirstName` → `preferred_first_name`. Looping over each character and checking `.isupper()` is exactly the idea.

### twttr.py: correct

Checking `if char not in vowels` with `vowels = "aeiouAEIOU"` handles both cases in one step.

### nutrition.py: one change

`Tomato` prints `Item not found.`, but the spec says to ignore anything that isn't a fruit, so nothing should print. check50 tests this.

A dict can also be checked directly with `in`, so the loop isn't needed:

```python
fruit = input("Item: ").lower()
if fruit in fruits:
    print(f"Calories: {fruits[fruit]}")
```

### plates.py: one missing rule

The rule "no periods, spaces or punctuation" isn't checked. These come out **Valid** but should be Invalid:

- `CS.50`
- `HELLO,`
- `AB 12`

`PI3.14` is only Invalid by luck, because the dot comes after a number. One line at the top of `is_valid` covers it, since `.isalnum()` is True only when every character is a letter or a digit:

```python
if not s.isalnum():
    return False
```

### coke.py: three fixes

1. The function is defined but **never called**, so running the file does nothing. Add `coke()` at the bottom.
2. Only 25, 10 and 5 are accepted. Now `30` is taken off the amount due, but it should be ignored:
   ```python
   if coin in [25, 10, 5]:
       amount_due -= coin
   ```
3. The spec's wording is `Insert Coin: `, `Amount Due: 50` and `Change Owed: 10`, with capital letters and no "cents". check50 compares the text, so it must match.

## 11. What I learned this week

- `while` repeats while a condition is True; `for` goes through each item.
- `range(n)` for counting, and `_` when the counter isn't used.
- `while True` with `break` or `return` to keep asking until the input is valid.
- Lists keep values in order by position; dicts look values up by a key.
- `None` means no value.
- Nested loops for rows and columns.
- Read the spec's exact output wording, because check50 checks it word for word.
