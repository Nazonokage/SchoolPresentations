# Module 2 — Python II: OOP, Modules, Virtual Environments, Exceptions

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 2 of 16 (Prelim term) |
| Calendar window | Week 2, Dec 7 to 12 |
| Meetings | 1 meeting of about 3 hours (a holiday on Dec 8 shortens this week for some sections) |
| Meeting split | **First 45 minutes:** demo of the concepts. **Remaining time:** hands-on computer lab. Extra practice is **after class / async** |
| Estimated study time | About 3 hours in class + 3 hours after class |
| Tools needed | Python 3.12 or newer, VS Code, a terminal, internet access for one `pip install` (see the lab tips in Section E) |
| Focus of this module | **Applying code in the computer lab.** Reading is short; most of your time is spent typing and running programs |

### Learning Objectives

By the end of this module, you will be able to:

1. **Build** a class with attributes, methods, `__str__` and `__repr__`, and protect a value using `@property`.
2. **Compare** inheritance ("is-a") and composition ("has-a") and justify which one fits a given problem.
3. **Split** a program into modules and a package, and **explain** why `if __name__ == "__main__":` exists.
4. **Create** and use a virtual environment, install a package, and record dependencies in `requirements.txt`.
5. **Handle** errors with `try` / `except` / `finally`, raise your own exceptions, and read and write JSON files with `with open(...)`.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Variables, f-strings, `if` / `for` / `while` | Module 1, Python Fundamentals |
| Functions, `return`, docstrings | Module 1 |
| `list`, `dict`, `set` and list comprehensions | Module 1 |
| Reading error messages (`ValueError`, `KeyError`) | Module 1 |
| Design trade-offs and maintainability | Module 1, Software Design basics |

### What You Will Produce

**Lab Sheet 2**: a small object-oriented program, split across modules, that continues the **Sari-Sari Store Inventory Tracker**. In Module 1 it was one file with lists and dictionaries. Now it becomes classes in separate files that can load and save data as JSON.

---

## B. Main Lesson

### B1. Classes and Objects

A **class** is a blueprint. An **object** (also called an **instance**) is one thing built from that blueprint. In Module 1, each item was a dictionary. Now each item becomes an object that carries its own data **and** the actions that belong to it.

| Term | Meaning | Example |
|---|---|---|
| **Class** | Blueprint | `Item` |
| **Object / instance** | One thing made from the class | `Item(1, "Canned sardines", 25.0, 6, 1)` |
| **Attribute** | A variable that belongs to the object | `item.name` |
| **Method** | A function that belongs to the class | `item.restock(10)` |
| **`__init__`** | Special method that runs when an object is created | Sets the starting values |
| **`self`** | The object itself, always the first parameter of a method | `self.name = name` |

```python
class Item:
    """One product in the store."""

    def __init__(self, item_id, name, price, stock, category_id):
        self.id = item_id
        self.name = name
        self.price = price
        self.stock = stock
        self.category_id = category_id

    def restock(self, quantity):
        self.stock += quantity


sardines = Item(1, "Canned sardines", 25.0, 6, 1)
sardines.restock(10)
print(sardines.stock)
```

```text
16
```

**`__str__` and `__repr__`.** If you `print()` an object with no extra work, you get something unreadable:

```text
<__main__.Item object at 0x7fdf1c4c3290>
```

Two special methods fix that:

- `__str__` returns a friendly text for **users** (used by `print`).
- `__repr__` returns a precise text for **developers** (used in the REPL and in debugging).

**Why it matters.** Data and behavior live together. Instead of passing a dictionary to several loose functions, you tell the object what to do: `item.restock(10)`.

**Common mistake:** forgetting `self`. Writing `def restock(quantity):` causes `TypeError: restock() takes 1 positional argument but 2 were given`, and writing `stock += quantity` (no `self.`) creates a local variable that disappears.

### B2. Encapsulation by Convention and `@property`

**Encapsulation** means keeping an object's data safe so that only controlled code changes it. Python does not lock attributes. Instead, it uses a **convention**: a name starting with an underscore (`_stock`) means "internal, please do not touch it directly."

A **property** lets you run checks while the code still looks like a normal attribute:

```python
class Item:
    def __init__(self, item_id, name, price, stock, category_id):
        self.id = item_id
        self.name = name
        self.price = price
        self._stock = 0
        self.stock = stock          # goes through the setter below
        self.category_id = category_id

    @property
    def stock(self):                # reading: item.stock
        return self._stock

    @stock.setter
    def stock(self, value):         # writing: item.stock = 5
        if value < 0:
            raise ValueError("stock cannot be negative")
        self._stock = value
```

```text
>>> item = Item(9, "Rice", 52.0, 2, 1)
>>> item.stock = -5
ValueError: stock cannot be negative
```

> **Design lens:** this is **information hiding**. Anyone using `Item` can write `item.stock = 5` and never needs to know a rule is checking the value. If the rule changes later, only one place changes.

**Common mistake:** naming the property and the stored value the same (`self.stock = value` inside the `stock` setter). That calls the setter again forever and ends in `RecursionError`. Store the real value in `_stock`.

### B3. Inheritance vs. Composition

| | **Inheritance** | **Composition** |
|---|---|---|
| Relationship | **"is-a"** | **"has-a"** |
| Example | A `PerishableItem` **is an** `Item` | An `Inventory` **has** items |
| Meaning | New class reuses and extends a parent | One object holds other objects |
| Risk | Tight coupling to the parent; deep chains get confusing | Slightly more code to set up |

```python
class PerishableItem(Item):
    """An item that expires, such as fresh milk."""

    def __init__(self, item_id, name, price, stock, category_id, expires):
        super().__init__(item_id, name, price, stock, category_id)
        self.expires = expires

    def __str__(self):
        return super().__str__() + f"  expires: {self.expires}"
```

```text
Fresh milk         PHP  30.00  stock: 5  expires: 2026-12-15
```

`super()` means "the parent class," so you reuse its code instead of copying it.

> **Design lens: prefer composition when unsure.** Ask: *"Is it truly an 'is-a' relationship, and will every behavior of the parent still make sense?"* A `PerishableItem` really is an `Item`. But an `Inventory` is **not** a list; it **has** a list. Making `Inventory` inherit from `list` would expose methods you never want users to call, and would make later changes harder.

**`@dataclass` (short intro).** For classes that mostly just hold data, `@dataclass` writes `__init__`, `__repr__` and `==` for you:

```python
from dataclasses import dataclass


@dataclass
class Category:
    id: int
    name: str


print(Category(1, "Drinks"))
print(Category(1, "Drinks") == Category(1, "Drinks"))
```

```text
Category(id=1, name='Drinks')
True
```

The `: int` and `: str` are **type hints**. Python does not enforce them, but they document what you expect.

**Common mistake:** using inheritance just to reuse a few lines of code. If the relationship is not truly "is-a," use composition or a plain helper function.

### B4. Modules and Packages

A **module** is simply a `.py` file you can import. A **package** is a folder of modules that contains an `__init__.py` file (it can be empty).

| Statement | Meaning |
|---|---|
| `import json` | Use the module as `json.dump(...)` |
| `from dataclasses import dataclass` | Pull one name in directly |
| `from .models import Item` | **Relative import**: from the file `models.py` in the *same package* |
| `from app.inventory import Inventory` | **Absolute import**: starting from the project root |

Why split code into files? **One responsibility per module.** Each file has one clear job, so you can find, test and change code without breaking unrelated parts.

```mermaid
flowchart TD
    main[main.py<br/>runs the program] --> inv[app/inventory.py<br/>Inventory class]
    main --> sto[app/storage.py<br/>load and save JSON]
    inv --> mod[app/models.py<br/>Item, Category, errors]
    sto --> mod
```

Notice that `models.py` imports nothing from the others. Arrows point **toward** the simplest, most stable code. That is **low coupling** in action.

**The `__main__` guard.** Every file has a built-in variable `__name__`. When you run a file directly, `__name__` equals `"__main__"`. When another file imports it, `__name__` is the module's name.

```python
def main():
    print("Starting the tracker")


if __name__ == "__main__":
    main()
```

The `if` block runs only when you run the file directly, not when someone imports it. This lets a file work both as a program and as a reusable module.

**Common mistakes:**

- Running a file inside a package directly (`py app/inventory.py`) breaks relative imports: `ImportError: attempted relative import with no known parent package`. Always run from the project root: `py main.py`.
- Forgetting `__init__.py` is usually fine in modern Python, but add it anyway. It makes the package obvious to you and to your tools.

### B5. Virtual Environments and Dependencies

A **virtual environment** (venv) is a private folder of Python packages for one project. Without it, every project shares one global set of packages, and upgrading a library for one project can break another.

| Command (Windows PowerShell) | What it does |
|---|---|
| `py -m venv .venv` | Create a venv in a folder named `.venv` |
| `.venv\Scripts\Activate.ps1` | Activate it (your prompt shows `(.venv)`) |
| `pip install tabulate` | Install a package **into the venv only** |
| `pip freeze > requirements.txt` | Save the installed packages and versions |
| `pip install -r requirements.txt` | Recreate the same setup on another machine |
| `deactivate` | Leave the venv |

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install tabulate
pip freeze > requirements.txt
```

```text
tabulate==0.10.0
```

Your version number may be different. That is normal.

**Common mistakes:**

- Installing packages **without** activating the venv. They go into the global Python and your project cannot be reproduced.
- Committing `.venv/` to Git. It is large and machine-specific. In Module 3 you will add it to `.gitignore`. Share `requirements.txt` instead.
- On Windows, PowerShell may refuse to run the activation script (*"running scripts is disabled on this system"*). See the troubleshooting table in Section E.

### B6. Exceptions and Files

An **exception** is an error that stops the program unless you handle it. Use `try` / `except` to deal with problems you can expect.

```python
try:
    qty = int(input("How many? "))
except ValueError:
    print("Please type a whole number.")
else:
    print(f"You chose {qty}.")      # runs only if no error happened
finally:
    print("Done.")                  # always runs, error or not
```

| Block | When it runs |
|---|---|
| `try` | Code that might fail |
| `except SomeError` | If **that** error happens |
| `else` | If **no** error happened |
| `finally` | Always, used for cleanup |

**Raising your own errors.** If a rule is broken, stop and say so with `raise`. You can create a specific error type by subclassing `Exception`:

```python
class OutOfStockError(Exception):
    """Raised when someone tries to sell more than we have."""


def sell(self, quantity):
    if quantity > self._stock:
        raise OutOfStockError(f"only {self._stock} left, cannot sell {quantity}")
    self._stock -= quantity
```

> **Design lens:** a clear error name like `OutOfStockError` lets the caller handle *that* situation specifically, and also makes bugs easier to read in an error message.

**Files and JSON.** Always open files with `with`, which closes the file for you even if an error happens. **JSON** is a plain-text format for lists and dictionaries that almost every language understands.

```python
import json

items = [{"id": 1, "name": "Canned sardines", "price": 25.0, "stock": 6}]

with open("data/items.json", "w", encoding="utf-8") as file:
    json.dump(items, file, indent=2)

with open("data/items.json", encoding="utf-8") as file:
    loaded = json.load(file)

print(loaded[0]["name"])
```

```text
Canned sardines
```

**Common mistakes:**

- A bare `except:` that catches everything hides real bugs. Catch the **specific** error you expect.
- Forgetting the `data/` folder exists. Opening a file in a missing folder raises `FileNotFoundError`. The project code below creates the folder with `Path(path).parent.mkdir(parents=True, exist_ok=True)`.

### B7. Eight System Design Concepts Thread

None of the eight concepts is implemented in this module. Two ideas to carry forward:

- **Persistence (saving to a file)** is the first step toward **reliability**: data survives a restart. You will move this job to a real database in Module 4.
- Keeping `Item` free of file or display code (**separation of concerns**) is what later lets you add **caching** (Module 7) without rewriting your data rules.

---

## C. Analogies and Use Cases

### Analogies

**1. A class is the recipe card; objects are the dishes.**
At a carinderia, one adobo recipe makes many plates. Each plate (object) is separate: one can be out of rice, another has extra sauce. The recipe (class) is written once.
*Design lesson: define behavior once in the class, then create as many objects as you need.*

**2. `@property` is the cashier window at the barangay hall.**
You do not walk into the records room and rewrite entries. You pass a request through the window, and the clerk checks it first. A negative stock value is like a form with no signature: it is rejected at the window.
*Design lesson: put the checking rules at the single entry point to your data.*

**3. Inheritance vs. composition is a family tree vs. a store shelf.**
A `PerishableItem` is a relative of `Item` (same family, extra traits). An `Inventory` is a shelf that *holds* items, but a shelf is not a kind of item.
*Design lesson: use inheritance only for true "is-a" relationships; use "has-a" for everything else.*

### Use Cases

**1. Online store with product types.** Physical goods, digital downloads and gift cards all have a name and price, but only physical goods need a weight and shipping address. A base `Product` class holds the shared parts, and subclasses add their own. A `ShoppingCart` **has** products (composition).
*Design lesson: inheritance for shared structure, composition for collections and helpers.*

**2. School portal grade export.** The portal saves grades to JSON for another system to read. If a file is missing or damaged, `try` / `except` shows a clear message and keeps the portal running instead of crashing in front of a teacher.
*Design lesson: expect failures at the edges (files, input, networks) and handle them in one predictable place.*

**3. Ride-hailing app with several developers.** Each developer works in their own module (maps, payments, notifications) with a virtual environment and a `requirements.txt`, so everyone runs the same versions.
*Design lesson: modules give clear ownership and low coupling; `requirements.txt` makes "works on my machine" reproducible.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- A **class** bundles data and behavior; an **object** is one instance; `self` is the object itself.
- Use `__str__` for users and `__repr__` for developers.
- `@property` lets you validate a value while keeping simple `object.attribute` syntax.
- Inheritance means **"is-a"**; composition means **"has-a"**. When unsure, choose composition.
- A **module** is a file; a **package** is a folder with `__init__.py`; run your program from the project root.
- Every project gets its own **virtual environment**, and `requirements.txt` records its packages.
- Catch **specific** exceptions, use `with open(...)`, and raise your own errors when a rule is broken.

### FAQs

**1. When should I use a class and when is a dictionary enough?**
Use a dictionary for small, throwaway data. Use a class when the data has rules (like "stock cannot be negative") or actions (like `restock`). The store tracker's items now have both, so a class fits.

**2. I get `ImportError: attempted relative import with no known parent package`. What is wrong?**
You ran a file that lives inside a package directly (for example `py app/inventory.py`). Run the program from the project root with `py main.py`, which imports the package properly.

**3. Do I really need a virtual environment for a small project?**
Yes. It costs 10 seconds and prevents version conflicts later. It is also required in later modules, where `requirements.txt` is used to build Docker images.

**4. What is the difference between `__str__` and `__repr__`?**
`__str__` is for readable output to users; `__repr__` is for unambiguous output to developers. If you write only one, write `__repr__`, because Python falls back to it when `__str__` is missing.

**5. Why not catch every error with `except Exception:` to be safe?**
That hides bugs. If you mistype a variable name, a broad `except` silently swallows the `NameError` and you never learn why the program misbehaves. Catch only what you can actually handle.

**Next up:** In **Module 3** you will put this project under Git version control, publish it on GitHub, and learn why the folders and files are named the way they are.

---

## E. Guided Drills / Code Projects

> **This module is lab-first.** Reading is short on purpose. Use your computer lab time to type, run and break the code.

### Lab Session Plan (about 3 hours)

| Time | Activity | Where |
|---|---|---|
| 0:00 to 0:45 | Instructor demo: classes, properties, imports, venv, exceptions | In class |
| 0:45 to 1:30 | **Drill 1:** venv + package skeleton + `Item` class | In class (lab) |
| 1:30 to 2:30 | **Drill 2:** `Inventory`, `storage.py` and `main.py` | In class (lab) |
| 2:30 to 3:00 | Fix errors, save your work, ask questions | In class (lab) |
| After class | **Drill 3 (challenge)**, stretch goal, finishing Lab Sheet 2 | After class / async |

### Lab PC Tips (shared computers)

- **Save your work off the PC:** on a flash drive or cloud folder, since lab PCs may reset. Create your project folder there or copy it at the end.
- **`pip install` needs internet.** If it fails with a connection error, tell your instructor right away; do not spend your lab hour fighting it. Your project still runs without the one optional package.
- **Never save passwords** in the browser or terminal on a shared PC.

### Drill 1 (Guided): Skeleton, Virtual Environment and the `Item` Class

**Step 1.** Create the project folder and open it in VS Code.

```powershell
mkdir lab_sheet_2
cd lab_sheet_2
code .
```

```bash
mkdir lab_sheet_2 && cd lab_sheet_2 && code .
```

**Step 2.** Create and activate a virtual environment.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Expected: your prompt now starts with `(.venv)`.

**Step 3.** Install one package and record it.

```powershell
pip install tabulate
pip freeze > requirements.txt
type requirements.txt
```

```bash
pip install tabulate
pip freeze > requirements.txt
cat requirements.txt
```

```text
tabulate==0.10.0
```

(Your number may be different.)

**Step 4.** Create this structure. Make the `app` folder, and inside it create the four `.py` files. The empty `__init__.py` is intentional.

```text
lab_sheet_2/
├── .venv/
├── app/
│   ├── __init__.py       (empty)
│   ├── models.py
│   ├── inventory.py
│   └── storage.py
├── main.py
└── requirements.txt
```

**Step 5.** Type the following into `app/models.py`.

```python
"""Data classes for the store tracker."""
from dataclasses import dataclass

LOW_STOCK_LIMIT = 10


class OutOfStockError(Exception):
    """Raised when someone tries to sell more than we have."""


@dataclass
class Category:
    id: int
    name: str


class Item:
    """One product in the store."""

    def __init__(self, item_id, name, price, stock, category_id):
        self.id = item_id
        self.name = name
        self.price = price
        self._stock = 0          # leading underscore: "please use the property"
        self.stock = stock       # goes through the setter, so it is validated
        self.category_id = category_id

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            raise ValueError("stock cannot be negative")
        self._stock = value

    def is_low(self, limit=LOW_STOCK_LIMIT):
        return self._stock <= limit

    def restock(self, quantity):
        self.stock = self._stock + quantity

    def sell(self, quantity):
        if quantity > self._stock:
            raise OutOfStockError(
                f"only {self._stock} {self.name} left, cannot sell {quantity}"
            )
        self.stock = self._stock - quantity

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "stock": self._stock,
            "category_id": self.category_id,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["name"], data["price"],
                   data["stock"], data["category_id"])

    def __str__(self):
        return f"{self.name:<18} PHP {self.price:>6.2f}  stock: {self._stock}"

    def __repr__(self):
        return f"Item(id={self.id}, name={self.name!r}, stock={self._stock})"
```

**Step 6.** Test it in the REPL, from the project root.

```powershell
py
```

```text
>>> from app.models import Item
>>> sardines = Item(1, "Canned sardines", 25.0, 6, 1)
>>> print(sardines)
Canned sardines    PHP  25.00  stock: 6
>>> sardines
Item(id=1, name='Canned sardines', stock=6)
>>> sardines.stock = -3
ValueError: stock cannot be negative
>>> exit()
```

> **Pro tip:** the `@classmethod` named `from_dict` builds an `Item` from a dictionary. You will use it when loading JSON in Drill 2.

**Step 7 (optional, needs the `tabulate` package).** Try a formatted table:

```text
>>> from tabulate import tabulate
>>> rows = [["Canned sardines", 25.0, 6], ["Bottled water", 20.0, 0]]
>>> print(tabulate(rows, headers=["Name", "Price", "Stock"]))
Name               Price    Stock
---------------  -------  -------
Canned sardines       25        6
Bottled water         20        0
```

### Drill 2 (Semi-Guided): `Inventory`, JSON Storage and `main.py`

**Goal:** an `Inventory` class that **has** items, a storage module that saves and loads JSON, and a `main.py` that ties it together with error handling.

**Part A: `app/inventory.py`.** Fill in the bodies marked `# TODO`.

```python
"""The Inventory class: a collection of items and the rules for using them."""
from .models import LOW_STOCK_LIMIT


class Inventory:
    def __init__(self, items=None):
        self._items = list(items) if items else []

    def add(self, item):
        # TODO: append the item to self._items
        ...

    def find(self, name):
        """Return the item with this name (ignoring case), or None."""
        # TODO: loop through self._items, compare lower-case names
        ...

    def low_stock(self, limit=LOW_STOCK_LIMIT):
        # TODO: return a list of items where item.is_low(limit) is True
        ...

    def total_value(self):
        # TODO: return the sum of price * stock for every item
        ...

    def all_items(self):
        return list(self._items)

    def __len__(self):
        return len(self._items)
```

**Part B: `app/storage.py`.** Required behavior:

- `load_items(path)` returns a **list of `Item` objects** built with `Item.from_dict`.
- If the file does **not exist**, return an empty list (catch `FileNotFoundError`).
- If the file contains **bad JSON**, print a warning and return an empty list (catch `json.JSONDecodeError`).
- `save_items(path, items)` creates the parent folder if needed (`Path(path).parent.mkdir(parents=True, exist_ok=True)`) and writes the list of `item.to_dict()` values with `indent=2`.

Hints: `import json` and `from pathlib import Path`, plus `from .models import Item`.

**Part C: `main.py`.** Write a `main()` function that does the following in order, and finish the file with the `__main__` guard:

1. Loads items from `data/items.json`. If none are found, print `No saved data found. Using starter items.` and use these three:
   `Item(1, "Canned sardines", 25.00, 6, 1)`, `Item(2, "Bottled water", 20.00, 0, 2)`, `Item(3, "Instant noodles", 14.50, 24, 4)`.
2. Prints `Loaded 3 items.` (use the real count with `len(inventory)`), then each item.
3. Tries to sell 10 sardines inside `try` / `except OutOfStockError` and prints `Sale failed:` followed by the error message.
4. Restocks 10 sardines, sells 10, and prints `After restock and sale:` followed by the item's `repr`.
5. Prints `Low stock:` with a list of the low-stock item names, then `Total stock value: PHP 498.00` (format the number with `:,.2f`).
6. Saves everything back to `data/items.json` and prints `Saved to data/items.json`.

**Run it (twice):**

```powershell
py main.py
```

```bash
python3 main.py
```

**Expected output (first run):**

```text
No saved data found. Using starter items.
Loaded 3 items.
Canned sardines    PHP  25.00  stock: 6
Bottled water      PHP  20.00  stock: 0
Instant noodles    PHP  14.50  stock: 24
Sale failed: only 6 Canned sardines left, cannot sell 10
After restock and sale: Item(id=1, name='Canned sardines', stock=6)
Low stock: ['Canned sardines', 'Bottled water']
Total stock value: PHP 498.00
Saved to data/items.json
```

**Second run:** the first line `No saved data found...` disappears because the JSON file now exists, and the rest is identical.

**Checks:** a `data/items.json` file appears; deleting it and running again brings back the "No saved data" line; typing `{bad json` into the file and running prints the warning instead of crashing.

### Drill 3 (Challenge): Categories and a Grouped Report — *after class*

**Requirements.** Extend your project so the report is grouped by category.

- Use the `Category` dataclass. Create these four: `1 Canned goods`, `2 Drinks`, `3 Snacks`, `4 Noodles`.
- Add `Inventory.by_category(category_id)` that returns that category's items.
- In `main.py`, print a report like a heading per category followed by its items, and skip categories with no items.
- Add a new `UnknownCategoryError` and raise it if someone adds an item whose `category_id` is not in the list of categories. The program must catch it and print a friendly message instead of crashing.
- Keep the rule: **no file reading or printing inside `models.py`**.

**Acceptance criteria:**

- All previous behavior still works.
- Adding an item with `category_id=99` prints a friendly message and the program continues.
- Each class and function has a one-line docstring.
- No bare `except:` anywhere.

### Graded Deliverable: Lab Sheet 2

| Item | Details |
|---|---|
| Output | **Lab Sheet 2**: a small OOP program split across modules |
| Contents | The `lab_sheet_2` folder: `app/` package, `main.py`, `requirements.txt`, and a short `NOTES.txt` (3 to 5 sentences: which class is **inheritance** and which is **composition** in your project, and why) |
| Do **not** include | The `.venv/` folder |
| Due | At the start of your first **Module 3** meeting (week of Dec 14 to 18), unless your instructor sets a different time |
| Submission | One `.zip` file uploaded to the learning platform |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Classes and properties (`Item`, validation, `__str__`, `__repr__`) | 25 | Works exactly as in the drill; negative stock is rejected |
| Modules and package structure | 20 | Correct files and imports; runs with `py main.py` from the project root |
| Exceptions and JSON | 20 | Missing and bad files handled; custom error raised and caught |
| Virtual environment and `requirements.txt` | 10 | File lists the installed package; `.venv/` not submitted |
| Drill 3 (categories report) | 15 | Meets all acceptance criteria |
| `NOTES.txt` and code style | 10 | Clear reasoning about inheritance vs. composition; `snake_case` / `PascalCase` naming |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `ImportError: attempted relative import with no known parent package` | Ran a file inside `app/` directly | Run from the project root: `py main.py` |
| `ModuleNotFoundError: No module named 'app'` | Wrong folder, or you ran Python from inside `app/` | `cd` to the folder that contains `main.py`, then run again |
| `running scripts is disabled on this system` when activating | PowerShell execution policy blocks `Activate.ps1` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` and retry. On a locked lab PC, skip activation and use the venv's Python directly: `.venv\Scripts\python.exe main.py` |
| `'pip' is not recognized` | venv not active, or Python not on PATH | Use `py -m pip install tabulate` |
| `pip install` fails with a connection or proxy error | No internet or a restricted lab network | Tell your instructor; continue with the rest of the lab, since only the optional Step 7 needs the package |
| `TypeError: restock() takes 1 positional argument but 2 were given` | Missing `self` in the method definition | Write `def restock(self, quantity):` |
| `RecursionError: maximum recursion depth exceeded` | The property setter assigns to itself | Store the real value in `self._stock`, not `self.stock` |
| `FileNotFoundError: ... 'data/items.json'` | The `data/` folder does not exist | Use `Path(path).parent.mkdir(parents=True, exist_ok=True)` before writing |
| `json.decoder.JSONDecodeError` | The JSON file is empty or damaged | Delete the file and rerun, or catch the error as in `load_items` |

### Stretch Goal (optional)

Add a `PerishableItem(Item)` with an `expires` field (as in section B3). Update `to_dict` and `from_dict` so that perishable items save and load correctly. Then answer in `NOTES.txt`: *what gets awkward about inheritance when you load items from JSON?* (Hint: how does `from_dict` know which class to create?)

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** What does `self` refer to inside a method?

- A. The class that the method belongs to
- B. The specific object the method was called on
- C. The module that contains the class
- D. The parent class of the object

**Correct Answer: B**
`self` is the instance, so `sardines.restock(10)` runs with `self` pointing to `sardines`. A is the best wrong option: methods belong to the class, but `self` points to the *instance*, which is why two items can have different stock.

---

**Question 2.** What happens when this code runs?

```python
item = Item(9, "Rice", 52.0, 2, 1)
item.stock = -5
```

(Assume `Item` is the class with the `@property` setter from this module.)

- A. `stock` becomes `-5`
- B. `stock` stays `2` and nothing is printed
- C. A `NameError` is raised
- D. A `ValueError` is raised with the message "stock cannot be negative"

**Correct Answer: D**
Assigning to `item.stock` calls the setter, which checks the value and raises `ValueError`. A would be true only for a plain attribute; B is wrong because an error stops the line instead of silently ignoring it.

---

**Question 3.** Which relationship is best modeled with **composition** rather than inheritance?

- A. A `PerishableItem` and an `Item`
- B. An `Inventory` and the `Item` objects it holds
- C. A `Dog` and an `Animal`
- D. A `SavingsAccount` and a `BankAccount`

**Correct Answer: B**
An inventory **has** items; it is not a kind of item. A, C and D are all "is-a" relationships. A is the tempting wrong choice because both classes appear in our project, but a perishable item truly is an item.

---

**Question 4.** What is printed?

```python
try:
    qty = int("two")
except ValueError:
    print("A")
else:
    print("B")
finally:
    print("C")
```

- A. `B` then `C`
- B. `A` only
- C. `A` then `C`
- D. `C` only

**Correct Answer: C**
`int("two")` fails, so `except` prints `A`, `else` is skipped, and `finally` always prints `C`. B is wrong because `finally` runs whether or not an error happened.

---

**Question 5.** (Design reasoning) A teammate suggests making `Inventory` a subclass of Python's `list` so they can write `inventory.append(item)`. Why is composition the better design here?

- A. Subclassing `list` is not allowed in Python
- B. Composition runs faster than inheritance in every case
- C. An inventory is not a list; subclassing would expose list behavior you do not want, and it couples your design to `list`
- D. Composition is required whenever a class has more than one method

**Correct Answer: C**
An inventory has rules (low stock, total value), and exposing every list method makes it easy to break them. A is false, since you can subclass `list`, and B is not a real rule.

---

**Question 6.** (Short scenario) A classmate runs `py app/inventory.py` and gets `ImportError: attempted relative import with no known parent package`. Their code is correct. What do you tell them, and why does it work?

**Model Answer:** Run the program from the project root with `py main.py`. The relative import `from .models import ...` only works when `inventory.py` is loaded as part of the `app` package. Running it directly makes Python treat it as a standalone script with no parent package. Starting from `main.py` imports it as `app.inventory`, so the package is known.

---

**Question 7.** (Short scenario) You write `load_items()` with a bare `except:` that returns an empty list on any error. Later, a typo in your code (`Itme.from_dict`) makes every load return an empty list, and you cannot see why. What was the mistake, and how do you fix it?

**Model Answer:** A bare `except:` catches every error, including your own bugs, so the `NameError` was hidden and silently replaced by an empty list. Catch only the errors you expect (`FileNotFoundError` and `json.JSONDecodeError`), so unexpected bugs still show up with a clear error message.
