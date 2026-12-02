# Module 1 — Intro to Software Design + Python Fundamentals I

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 1 of 16 (Prelim term) |
| Calendar window | Week 1, Dec 1 to 5 |
| Meetings | 2 meetings of about 3 hours each |
| Meeting split | **Meeting 1:** design intro, Python setup, types, control flow. **Meeting 2:** functions, collections, drills |
| Estimated study time | About 6 hours in class + 3 to 4 hours after class |
| Tools needed | Python 3.12 or newer, VS Code (with the Python extension), a terminal (PowerShell on Windows) |
| Python version assumed | 3.12+ (no Flask or other libraries yet) |

### Learning Objectives

By the end of this module, you will be able to:

1. **Explain** the difference between software design and implementation, and why poor design is expensive.
2. **Classify** requirements as functional or non-functional, and name the main quality attributes (maintainability, performance, security, and so on).
3. **Write** Python programs that use variables, operators, strings, `if`/`for`/`while`, and functions.
4. **Choose** the right collection (`list`, `tuple`, `dict`, `set`) for a given piece of data.
5. **Debug** the most common beginner errors (`SyntaxError`, `NameError`, `TypeError`, `ValueError`, `KeyError`) by reading the error message.

### Recap of Earlier Ideas

This is the first module, so there is nothing to recap. You only need basic computer skills: creating folders, saving files, and typing commands in a terminal. If you have programmed before in any language, great. If not, this module assumes you are starting from zero.

### What You Will Produce

**Lab Sheet 1**: a small set of Python files that build the first version of our running example, a **command-line Sari-Sari Store Inventory Tracker**, using plain lists and dictionaries. You will also receive a deliberately messy script. **Keep it untouched**: you will audit and fix it in Module 9.

---

## B. Main Lesson

### B1. What Is Software Design?

**Software design** is deciding *how a system is structured* before (and while) you write it: what the parts are, what data each part holds, and how the parts talk to each other. **Implementation** is writing the code that makes that structure real.

| | Design | Implementation |
|---|---|---|
| Question it answers | "What are the parts and how do they fit?" | "How do I code this part?" |
| Example (store tracker) | "Each item has a name, price and stock. Stock is changed only through one function." | Writing the `restock()` function in Python |
| Output | Diagrams, notes, data models, decisions | Working code |
| Cost of a mistake | Found late = expensive to fix | Usually quick to fix |

**Why it matters.** Poor design rarely breaks the program on day one. It shows up later as bugs that keep coming back, and as changes that take days instead of minutes. Imagine adding a "category" field to every item. If the item data is scattered across ten places, you must edit ten places and hope you did not miss one.

**Common mistake:** thinking design is "extra paperwork." In practice, ten minutes of planning on paper often saves hours of rewriting.

> **Design lens:** You will not draw formal diagrams until Module 10. For now, "design" means asking one question before every program: *"What data do I have, and which part of the code is responsible for it?"*

### B2. Quality Attributes and Trade-offs

A **quality attribute** is a property of the software that is not a feature, but still matters to users and developers.

| Quality attribute | Plain meaning | Store tracker example |
|---|---|---|
| **Maintainability** | Easy to change and fix | Changing the tax rate in one place |
| **Readability** | Easy for a human to understand | Clear names like `stock`, not `s` |
| **Testability** | Easy to check that it works | A function you can call with sample data |
| **Performance** | Fast enough | Searching 10,000 items quickly |
| **Reliability** | Keeps working, does not lose data | Stock count survives a restart |
| **Security** | Protects data and access | Only the owner can change prices |
| **Scalability** | Handles growth | Works with 10 items today and 10,000 later |

You cannot maximize all of them at once. Design is mostly about **trade-offs**: improving one attribute often costs another.

> **Design lens (trade-off example):** Keeping a copy of recent results in memory (**caching**) makes reads faster, but the copy can become **stale** (out of date). You will build a real cache in Module 7. For now, remember the pattern: *every speed-up has a price.*

**Common mistake:** saying "my program is good" without saying *good at what*. A program can be fast but unreadable, or readable but slow. Always name the attribute.

### B3. Functional vs. Non-Functional Requirements

A **requirement** is something the system must do or be.

| Type | Describes | Examples for the store tracker |
|---|---|---|
| **Functional** | *What* the system does | "Show all items." "Add a new item." "Mark an item as restocked." |
| **Non-functional** | *How well* it does it | "Search results appear in under 1 second." "Prices are never lost if the laptop restarts." |

A quick test: if you can phrase it as "The system shall *do* something," it is probably functional. If it describes speed, safety, size, uptime or ease of use, it is non-functional.

**Common mistake:** writing only functional requirements. Non-functional ones decide most design choices later (for example, "must handle 100 users at once" pushes you toward Redis in Module 7).

### B4. Where Design Fits in the SDLC

The **SDLC** (Software Development Life Cycle) is the sequence of stages software goes through.

```mermaid
flowchart LR
    A[Requirements] --> B[Design]
    B --> C[Implementation]
    C --> D[Testing]
    D --> E[Deployment]
    E --> F[Maintenance]
    F -.new needs.-> A
```

| Stage | Question it answers |
|---|---|
| Requirements | What does the user need? |
| **Design** | How will we structure the solution? |
| Implementation | Write the code |
| Testing | Does it do what we said? |
| Deployment | How do users get it? |
| Maintenance | Fix bugs and add changes over time |

The dotted arrow matters: software is never "finished." **Maintenance is usually the longest and costliest stage**, which is why this course keeps coming back to maintainability.

### B5. Eight System Design Concepts Thread

This module does not implement any of the eight concepts (caching, async processing, load balancing, replication, sharding, CDNs, monitoring, CAP theorem). Here is where Module 1 connects to them:

- **Caching** appeared above as a trade-off example (speed vs. staleness). You implement it in **Module 7**.
- The idea of **quality attributes** (performance, reliability, scalability) is the vocabulary you will use in the **Scaling Plan** later in the course.

> You do not need to memorize the eight concepts now. Just know that every one of them is a *trade-off between quality attributes*.

### B6. Python Setup

You need Python **3.12 or newer** and **VS Code**.

1. Install Python from the official Python website. On Windows, tick **"Add python.exe to PATH"** during installation. (Installer screens change, so check the current official instructions if yours looks different.)
2. Install VS Code and add the **Python** extension.
3. Open a terminal and check the version.

**Windows (PowerShell):**

```powershell
py --version
```

**macOS / Linux:**

```bash
python3 --version
```

Expected output (your exact number may be higher):

```text
Python 3.12.3
```

> **Command note:** On Windows, `py` (the Python launcher) is the most reliable command. `python` also works if PATH was set correctly. In this guide, `python` means "use `py` on Windows or `python3` on macOS/Linux" if your plain `python` command is not found.

**The REPL.** Typing just `py` (or `python3`) opens an interactive prompt where each line runs immediately. It is great for experiments.

```text
>>> 2 + 3
5
>>> "sari" + "-sari"
'sari-sari'
>>> exit()
```

On Windows you can also exit with `Ctrl+Z` then `Enter`; on macOS/Linux use `Ctrl+D`.

**Running a script.** Save code in a file ending in `.py`, then run it:

```powershell
py hello.py
```

```bash
python3 hello.py
```

**Common mistake:** typing `py hello.py` inside the REPL (where you see `>>>`). Exit the REPL first.

### B7. Variables and Basic Types

A **variable** is a name that points to a value. Python figures out the **type** automatically.

| Type | Meaning | Example |
|---|---|---|
| `int` | Whole number | `stock = 24` |
| `float` | Decimal number | `price = 14.50` |
| `str` | Text | `name = "Instant noodles"` |
| `bool` | `True` or `False` | `in_stock = True` |
| `None` | "no value yet" | `last_buyer = None` |

```python
name = "Instant noodles"
price = 14.50
stock = 24
in_stock = stock > 0

print(name, price, stock, in_stock)
print(type(price))
```

```text
Instant noodles 14.5 24 True
<class 'float'>
```

**f-strings** put values inside text. Start the string with `f` and put variables in `{}`:

```python
print(f"{name} costs PHP {price:.2f} ({stock} left)")
```

```text
Instant noodles costs PHP 14.50 (24 left)
```

`:.2f` means "show 2 decimal places." `:>8` right-aligns in 8 spaces, `:<18` left-aligns in 18, and `:,` adds thousands commas.

**`input()` and `print()`.** `input()` always returns a **string**, even if the user types digits. Convert it yourself:

```python
qty = int(input("How many? "))
print(f"You bought {qty} pieces.")
```

**Common mistake:** forgetting to convert. `"5" * 3` gives `"555"` (text repeated), not `15`.

### B8. Operators and Expressions

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+ - *` | Add, subtract, multiply | `14.5 * 2` | `29.0` |
| `/` | Division (always float) | `10 / 4` | `2.5` |
| `//` | Floor division | `10 // 3` | `3` |
| `%` | Remainder | `10 % 3` | `1` |
| `**` | Power | `2 ** 3` | `8` |
| `== != < > <= >=` | Comparison (gives `bool`) | `stock <= 10` | `True` or `False` |
| `and or not` | Combine conditions | `stock > 0 and price < 20` | `True` or `False` |

**Common mistake:** using `=` (assign) when you mean `==` (compare). `if stock = 0:` is a `SyntaxError`.

### B9. Strings: Methods and Slicing

Strings are sequences of characters. Counting starts at **0**; negative numbers count from the end.

```python
label = "Canned sardines"

print(label.upper())        # CANNED SARDINES
print(label.lower())        # canned sardines
print(label.replace("Canned", "Fresh"))
print(label.split(" "))     # ['Canned', 'sardines']
print(len(label))           # 15
print(label[0])             # C
print(label[:6])            # Canned   (start to index 5)
print(label[-8:])           # sardines (last 8 characters)
print("  rice ".strip())    # rice
```

The slice `text[start:stop]` includes `start` but **excludes** `stop`.

**Common mistake:** trying to change a string in place (`label[0] = "c"` fails). Strings are **immutable**; build a new string instead.

### B10. Control Flow

**Decisions with `if / elif / else`.** Python uses **indentation** (4 spaces) to show what belongs inside a block, and a colon `:` ends the header line.

```python
stock = 6

if stock == 0:
    status = "OUT OF STOCK"
elif stock <= 10:
    status = "low"
else:
    status = "ok"

print(status)
```

```text
low
```

**Loops.** Use `for` when you know what to loop over, and `while` when you loop until a condition changes.

```python
for i in range(1, 10, 3):      # start, stop (excluded), step
    print(i, end=" ")
```

```text
1 4 7 
```

```python
items = ["rice", "egg", "salt"]
for number, name in enumerate(items, start=1):
    print(number, name)
```

```text
1 rice
2 egg
3 salt
```

```python
answer = ""
while answer != "q":
    answer = input("Type q to quit: ")
```

- `break` leaves the loop immediately.
- `continue` skips to the next round.
- A `while` loop whose condition never becomes false runs forever. Stop it with `Ctrl+C`.

> **Design lens:** a program is mostly *decisions* (`if`) and *repetition* (`for`/`while`). Notice how often real programs repeat the same decision in many places. That repetition is a design problem we will name in Module 9.

### B11. Functions

A **function** is a named, reusable block of code. It takes **parameters** (inputs) and may **return** a result.

```python
def total_price(price, quantity, tax_rate=0.12):
    """Return the total cost including tax."""
    subtotal = price * quantity
    return subtotal + subtotal * tax_rate

print(total_price(9.0, 2))
print(total_price(9.0, 2, tax_rate=0))
```

```text
20.16
18.0
```

| Idea | Meaning |
|---|---|
| **Default argument** | `tax_rate=0.12` is used when the caller does not give one |
| **Keyword argument** | `tax_rate=0` names the parameter when calling |
| **`return`** | Sends a value back. Without it, the function gives back `None` |
| **Docstring** | The `"""..."""` text under `def` that explains the function |
| **Scope** | Variables created inside a function exist only inside it |

> **Design lens:** a good function does **one thing** and has a clear name (`total_price`, not `do_stuff`). This is the first small step toward the "single responsibility" idea in Module 9.

**Common mistake:** printing inside a function instead of returning. If you only `print`, the caller cannot reuse the value.

```python
def add_tax(price):
    total = price * 1.12      # forgot "return total"

print(add_tax(100))
```

```text
None
```

### B12. Collections

| Collection | Ordered? | Changeable? | Duplicates? | Use it for | Example |
|---|---|---|---|---|---|
| `list` | Yes | Yes | Yes | A sequence of things | `["rice", "egg"]` |
| `tuple` | Yes | No | Yes | A fixed group | `(10.5, 122.9)` |
| `dict` | Yes (by insertion) | Yes | Unique keys | Looking up by a label | `{"name": "rice", "stock": 20}` |
| `set` | No | Yes | No | Unique values, membership tests | `{"rice", "egg"}` |

```python
names = ["rice", "egg", "salt"]
names.append("sugar")
print(names[0], len(names))

item = {"name": "Bottled water", "price": 20.0, "stock": 0}
item["stock"] += 12                 # update
print(item["name"], item["stock"])
print(item.get("category", "none")) # safe lookup with a default

categories = {"snacks", "drinks", "snacks"}
print(categories)                    # duplicates removed
```

```text
rice 4
Bottled water 12
none
{'drinks', 'snacks'}
```

The order of items printed from a `set` can differ on your machine; sets are unordered.

**A list of dicts** is the structure we use for the store tracker:

```python
items = [
    {"name": "Instant noodles", "price": 14.50, "stock": 24},
    {"name": "Canned sardines", "price": 25.00, "stock": 6},
]
```

**List comprehensions (intro).** A short way to build a list from another list:

```python
names = ["rice", "egg", "salt"]
three_letter = [n.upper() for n in names if len(n) == 3]
print(three_letter)
```

```text
['EGG']
```

It reads: "for each `n` in `names`, if its length is 3, keep `n.upper()`."

**Common mistakes:**

- `KeyError`: asking a dict for a key that does not exist. Use `.get()` or check with `in` first.
- Storing related data in **parallel lists** (`names`, `prices`, `stocks`) and hoping the positions always match. One dict per item keeps the data together.

### B13. Reading Error Messages

Python tells you the file, the line number and the kind of error. **Read from the bottom up**: the last line names the error.

| Error | Typical cause | Example |
|---|---|---|
| `SyntaxError` | Missing colon, quote or bracket | `if stock > 0` (no `:`) |
| `IndentationError` | Inconsistent spaces | Mixing tabs and spaces |
| `NameError` | Using a name that was never defined (or misspelled) | `print(pricee)` |
| `TypeError` | Wrong type for an operation | `"Total: " + 5` |
| `ValueError` | Right type, wrong content | `int("abc")` |
| `KeyError` | Missing dictionary key | `item["brand"]` |

```text
>>> "Total: " + 5
TypeError: can only concatenate str (not "int") to str
```

> **Pro tip:** copy the **last line** of the error into your notes along with the fix. After a week you will recognize most of them on sight.

---

## C. Analogies and Use Cases

### Analogies

**1. Design vs. implementation is the sari-sari store floor plan vs. building the shelves.**
Before any carpenter cuts wood, the owner decides: snacks near the door, the cash box under the counter, the ice bucket where the water cannot reach the noodles. Moving shelves after they are built is slow and costly. Moving a line on a sketch is easy.
*Design lesson: cheap mistakes are the ones you find on paper.*

**2. A dictionary is the price board on the store wall.**
You do not read every line from the top to find the price of sardines. You look up the *label* ("sardines") and get the value at once. A list is more like a queue at the counter: position matters, and you reach the person by counting from the front.
*Design lesson: choose the structure that matches how you will ask your questions.*

**3. A loop is a jeepney going around its route.**
It keeps repeating the same route until a condition says stop (end of the day, or the driver changes direction). A `for` loop is a route with a fixed list of stops; a `while` loop is "drive until the tank is empty." Break out of it only when you have a reason.
*Design lesson: repetition is powerful, but every loop needs a clear way to end.*

### Use Cases

**1. Online store.** The functional requirements are "add to cart" and "pay." The non-functional ones are "the checkout page loads in about 2 seconds" and "payment details are never shown on screen." If only the first group is written down, the team builds a store that works but is slow and unsafe.
*Design lesson: write non-functional requirements early, because they drive structure.*

**2. School portal during enrollment week.** Normally a few users log in, but on enrollment day thousands arrive at once. A portal designed only for the normal day slows down or crashes at the worst moment.
*Design lesson: quality attributes like scalability and reliability matter most under peak load, and they are cheaper to plan than to patch.*

**3. Ride-hailing app.** Showing nearby drivers quickly matters more than showing a perfectly up-to-the-second position. A small delay is acceptable, but a slow screen is not.
*Design lesson: this is a trade-off. You accept slightly stale data to gain speed, which is exactly the idea behind caching in Module 7.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- **Design** decides the structure; **implementation** writes the code. Mistakes in design cost the most to fix.
- Quality attributes (maintainability, performance, security, and so on) compete; design is about **trade-offs**.
- **Functional** requirements say *what*; **non-functional** requirements say *how well*.
- The SDLC loops: maintenance leads to new requirements, so write code you can change.
- Python uses **indentation** and a colon to form blocks; `input()` always returns a string.
- Pick collections by how you will use them: `list` for sequences, `dict` for lookups, `set` for unique values.
- Functions should do **one thing** and **return** values rather than only printing them.

### FAQs

**1. Why do we study design in a course that starts with `print("Hello")`?**
Because habits form early. If you learn to name things clearly and keep functions small from week one, the later modules (Docker, Redis, MVC) will make much more sense.

**2. I get `'python' is not recognized as an internal or external command`. What do I do?**
Python is either not installed or not on your PATH. Try `py --version` first. If that fails, reinstall Python and tick **"Add python.exe to PATH,"** then open a **new** terminal window.

**3. What is the difference between a `list` and a `tuple`?**
A list can change after creation (add, remove, edit). A tuple cannot. Use a tuple for data that should stay fixed, like a pair of coordinates.

**4. Why does my code say `IndentationError` when it looks fine?**
You probably mixed tabs and spaces, or indented one line by 3 spaces and another by 4. In VS Code, use 4 spaces everywhere and let the editor convert tabs.

**5. Is it okay to copy code from the internet or an AI tool?**
Only if you can explain every line. In the Prelim exam and in your defense, you will be asked *why* the code works. Copying without understanding is the quickest way to fail those questions.

**Next up:** In **Module 2** you will turn these loose functions and dictionaries into classes, split your code across several files, and use virtual environments.

---

## E. Guided Drills / Code Projects

> **Time plan.** Drills 1 and 2 are done **in class** (Meeting 2). Drill 3, the mini drills and the messy script handout are **after class / async**.
> Create one folder, `lab_sheet_1`, and keep all files for this module inside it.

### Drill 1 (Guided): Inventory List and Report — *in class*

**Goal:** Display the store's items, compute the total stock value, and label each item's status.

**Step 1.** Create the folder and open it in VS Code.

```powershell
mkdir lab_sheet_1
cd lab_sheet_1
code .
```

```bash
mkdir lab_sheet_1 && cd lab_sheet_1 && code .
```

**Step 2.** Create a file named `inventory_v1.py` and type this (do not copy-paste; typing builds muscle memory):

```python
store_name = "Aling Nena's Sari-Sari Store"
items = [
    {"name": "Instant noodles", "price": 14.50, "stock": 24},
    {"name": "Canned sardines", "price": 25.00, "stock": 6},
    {"name": "Bottled water", "price": 20.00, "stock": 0},
]

print(f"=== {store_name} ===")
for number, item in enumerate(items, start=1):
    print(f"{number}. {item['name']:<18} PHP {item['price']:>6.2f}  stock: {item['stock']}")

total_value = 0
for item in items:
    total_value += item["price"] * item["stock"]
print(f"Total stock value: PHP {total_value:,.2f}")

for item in items:
    if item["stock"] == 0:
        status = "OUT OF STOCK"
    elif item["stock"] <= 10:
        status = "low"
    else:
        status = "ok"
    print(f"{item['name']}: {status}")
```

**Step 3.** Run it.

```powershell
py inventory_v1.py
```

```bash
python3 inventory_v1.py
```

**Expected output:**

```text
=== Aling Nena's Sari-Sari Store ===
1. Instant noodles    PHP  14.50  stock: 24
2. Canned sardines    PHP  25.00  stock: 6
3. Bottled water      PHP  20.00  stock: 0
Total stock value: PHP 498.00
Instant noodles: ok
Canned sardines: low
Bottled water: OUT OF STOCK
```

**Step 4 (think).** Look at the number `10`. If the owner wants "low" to mean 15 instead, how many places must you change? (Answer: only one right now, but it is a **magic number**. Drill 2 fixes it.)

### Drill 2 (Semi-Guided): Turn the Report into Functions — *in class*

**Goal:** Reorganize the code into small functions with one job each. Create `inventory_v2.py`. The starter below has the function **headers and docstrings**; you write the bodies where you see `# TODO`.

```python
LOW_STOCK_LIMIT = 10

items = [
    {"name": "Instant noodles", "price": 14.50, "stock": 24},
    {"name": "Canned sardines", "price": 25.00, "stock": 6},
    {"name": "Bottled water", "price": 20.00, "stock": 0},
]


def format_item(item):
    """Return one display line for an item."""
    # TODO: return an f-string like "Canned sardines    PHP  25.00  stock: 6"


def find_item(items, name):
    """Return the item whose name matches (ignoring case), or None."""
    # TODO: loop through items, compare name.lower() values, return the match
    # TODO: if the loop ends with no match, return None


def low_stock(items, limit=LOW_STOCK_LIMIT):
    """Return a list of items with stock at or below the limit."""
    # TODO: build and return a list (hint: a list comprehension works)


def restock(item, quantity):
    """Add quantity to an item's stock."""
    # TODO: increase item["stock"] by quantity


found = find_item(items, "CANNED SARDINES")
print(format_item(found))
restock(found, 10)
print(format_item(found))
print("Needs restocking:")
for item in low_stock(items):
    print(" -", item["name"])
print(find_item(items, "Coke"))
```

**Expected output when your functions are correct:**

```text
Canned sardines    PHP  25.00  stock: 6
Canned sardines    PHP  25.00  stock: 16
Needs restocking:
 - Bottled water
None
```

**Checks:** `LOW_STOCK_LIMIT` is defined once at the top; no function prints except the final test lines; every function has a docstring.

### Drill 3 (Challenge): Menu-Driven Inventory — *after class*

**Requirements.** Create `inventory_v3.py`, a program that shows this menu in a loop until the user quits:

```text
1) Show all items
2) Search item
3) Add item
4) Restock item
5) Low-stock report
6) Quit
```

**Acceptance criteria:**

- Uses a **list of dicts** for data and **at least 4 functions** (not one long block of code).
- Option 3 refuses a negative price or stock and keeps asking until the value is valid.
- Typing letters where a number is expected does **not** crash the program (hint: look up `try` / `except ValueError`, a short preview; Module 2 explains it fully).
- Searching or restocking an item that does not exist prints a friendly message.
- No magic numbers: `LOW_STOCK_LIMIT` and the menu quit number are named constants.

### 12 Mini Drills (Lab Sheet 1 Part A) — *after class*

Put each in its own file named `drill_01.py` to `drill_12.py`. Each should be under 15 lines.

| # | Task | Topic |
|---|---|---|
| 1 | Print your name and program using an f-string | print, f-strings |
| 2 | Ask for a price and quantity; print the total with 2 decimals | `input`, `float`, `int` |
| 3 | Compute the 12% tax on a number the user enters | operators |
| 4 | Given `"Instant Noodles"`, print it in upper case, its length, and its first 7 letters | strings, slicing |
| 5 | Ask for stock; print "OUT", "LOW" (1 to 10) or "OK" | `if/elif/else` |
| 6 | Print the numbers 1 to 20 that are divisible by 3 | `for`, `range`, `%` |
| 7 | Keep asking for a password until the user types `"tindahan"` | `while` |
| 8 | Write `is_even(n)` that returns `True` or `False` and test it on 4 numbers | functions, `return` |
| 9 | Write `average(numbers)` for a list and print the average of `[12, 15, 9]` | functions, lists |
| 10 | Make a dict for one item; update its stock; print it with `.get()` for a missing key | dict |
| 11 | Remove duplicates from `["rice","egg","rice","salt","egg"]` using a `set` | set |
| 12 | From `[14.5, 25.0, 20.0, 52.0]`, build a list of prices above 20 using a comprehension | comprehension |

### Messy Script Handout (keep untouched)

Your instructor will give you a deliberately poor script. Here is a sample of the kind of code you will receive. Save it as `messy_inventory.py`, run it once to see it works, then **do not fix it**. You will return to it in Module 9.

```python
# messy_inventory.py - DO NOT FIX YET. We will audit this in Module 9.
n = ["rice", "egg", "salt", "sugar"]
p = [52.0, 9.0, 12.0, 14.5]
s = [20, 0, 5, 3]
print("INVENTORY")
for i in range(len(n)):
    print(n[i], p[i], s[i])
    if s[i] < 5:
        print("LOW!", n[i])
total = 0
for i in range(len(n)):
    total = total + p[i] * s[i] * 1.0
print("Total:", total)
# receipt for 2 eggs
print("Receipt")
print("egg", 9.0 * 2)
print("TOTAL", 9.0 * 2 + 9.0 * 2 * 0.12)
# receipt for 3 sugar
print("Receipt")
print("sugar", 14.5 * 3)
print("TOTAL", 14.5 * 3 + 14.5 * 3 * 0.12)
```

```text
INVENTORY
rice 52.0 20
egg 9.0 0
LOW! egg
salt 12.0 5
sugar 14.5 3
LOW! sugar
Total: 1143.5
Receipt
egg 18.0
TOTAL 20.16
Receipt
sugar 43.5
TOTAL 48.72
```

**Your only task now:** write 3 to 5 sentences in `messy_notes.txt` describing what you find hard to read or risky to change. This is your first design observation.

### Graded Deliverable: Lab Sheet 1

| Item | Details |
|---|---|
| Output | **Lab Sheet 1** |
| Contents | `inventory_v1.py`, `inventory_v2.py`, `inventory_v3.py`, `drill_01.py` to `drill_12.py`, `messy_inventory.py` (unchanged), `messy_notes.txt` |
| Due | At the start of your first **Module 2** meeting (week of Dec 7 to 12), unless your instructor sets a different time |
| Submission | One `.zip` of the `lab_sheet_1` folder, uploaded to the learning platform. (Git comes in Module 3, so no GitHub yet.) |
| Rule | Every file must run without errors using `py file.py` or `python3 file.py` |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Drill 1 and Drill 2 correct | 30 | Output matches the expected output exactly |
| Drill 3 meets all acceptance criteria | 25 | Menu works, handles bad input, uses functions and constants |
| 12 mini drills | 24 | 2 points each; each runs and solves its task |
| Code style | 11 | PEP 8 naming (`snake_case`), clear names, docstrings on functions |
| `messy_notes.txt` | 10 | 3 to 5 specific, honest observations about the messy script |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `'python' is not recognized...` | Python not on PATH | Use `py file.py`; or reinstall Python with "Add to PATH" ticked, then open a new terminal |
| `SyntaxError: expected ':'` | Missing colon after `if`, `for`, `def` or `while` | Add the colon at the end of the header line |
| `IndentationError: unexpected indent` | Mixed tabs and spaces, or uneven spaces | Use 4 spaces for every level; in VS Code, run "Convert Indentation to Spaces" |
| `NameError: name 'pricee' is not defined` | Typo or using a variable before creating it | Check spelling and make sure the variable is assigned above the line that uses it |
| `TypeError: can only concatenate str (not "int") to str` | Joining text and a number with `+` | Use an f-string: `f"Total: {total}"` |
| `ValueError: invalid literal for int() with base 10: 'abc'` | User typed non-digits into `int(input())` | Wrap in `try` / `except ValueError` and ask again |
| `KeyError: 'brand'` | Dict has no such key | Use `item.get("brand", "none")` or check `"brand" in item` |
| Program prints `None` | Function has no `return` | Add `return value` instead of only printing |
| Program never stops | `while` condition never becomes false | Press `Ctrl+C`, then make sure something inside the loop changes the condition |

### Stretch Goal (optional)

Make `inventory_v3.py` remember the data between runs. Save the `items` list to a file with the `json` module when the user quits, and load it back when the program starts. Module 2 teaches the file and JSON tools you need, so give it a try early and compare your approach to the lesson.
