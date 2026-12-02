# Module 9 — Design Principles, SOLID, Code Smells

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 9 of 16 (Pre-final term) |
| Calendar window | Week 9, Feb 12 to 13 (one meeting). Feb 11 is a holiday, so Thursday sections lose that day. The **audit is done async during College Week (Feb 15 to 19)** |
| Meetings | 1 meeting of about 3 hours, plus async audit work |
| Meeting split | **About 60 minutes:** concepts and examples. **About 100 minutes:** guided and semi-guided drills (review-based). **Remaining time:** start your audit |
| Estimated study time | About 3 hours in class + 4 to 5 hours async (the audit) |
| Tools needed | VS Code, Python 3.12+, your **midterm project** code, your `PAIN_POINTS.md`, and your old `messy_inventory.py` from Module 1 |
| Focus of this module | **Your own code is the material.** You learn names for the problems you already felt, and write an audit report. You do **not** fix the project yet |

### Learning Objectives

By the end of this module, you will be able to:

1. **Explain** cohesion and coupling, and **recognize** high and low examples in code.
2. **Apply** DRY, KISS, YAGNI and separation of concerns to judge a piece of code.
3. **Explain** each SOLID principle with a Python example, and **identify** which one a given code snippet violates.
4. **Identify** common code smells (long function, god file, duplicated code, magic numbers, SQL mixed into routes, primitive obsession, shotgun surgery).
5. **Write** an audit report listing at least 5 smells in your own midterm code, naming the violated principle and proposing a fix for each.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Quality attributes, maintainability, design trade-offs | Module 1 |
| Functions, classes, modules, composition vs. inheritance | Modules 1 and 2 |
| The `messy_inventory.py` handout (kept untouched) | Module 1 |
| MVC roles, and the midterm project's single `app.py` | Modules 4 and 8 |
| Raw SQL in routes, cache keys, Redis helpers | Modules 4 and 7 |
| Your **pain points list** | Module 8 |

### What You Will Produce

An **audit report** (1 to 2 pages) of your own **midterm code**: at least 5 smells, the principle each one violates, and a proposed fix. You will use it as the plan for the final-term refactor (Module 15). It is done asynchronously during College Week.

---

## B. Main Lesson

### B1. Why Design Principles?

Code is **read and changed far more often than it is written**. A principle is a rule of thumb that has helped many developers keep code easy to change. None of them is a law: each one is a **trade-off**, and good judgment decides when to apply it.

In Module 8 you wrote pain points in plain words. This module gives you the **vocabulary** professionals use, so you can describe the same problems precisely.

> **Design lens:** every principle in this module is a different way of lowering the **cost of change**. When you wonder "does this matter?", ask: *"If the requirement changes tomorrow, how many places must I edit, and how sure am I that nothing else breaks?"*

### B2. Cohesion and Coupling

| Term | Meaning | Aim for |
|---|---|---|
| **Cohesion** | How strongly the things **inside** one module or function belong together | **High** |
| **Coupling** | How much one module **depends on** other modules | **Low** |

| | High cohesion | Low cohesion |
|---|---|---|
| Example | `storage.py` only saves and loads | `utils.py` has tax math, file loading and string formatting |

| | Low coupling | High coupling |
|---|---|---|
| Example | A function receives an item and returns a total | A function reads global variables and opens its own database connection |

```mermaid
flowchart LR
    subgraph High coupling
        A1[routes] --- B1[SQL] --- C1[cache] --- D1[HTML] --- A1
        A1 --- C1
        B1 --- D1
    end
    subgraph Low coupling
        A2[routes] --> S2[service] --> R2[repository]
        S2 --> K2[cache]
    end
```

In the left picture, everything touches everything, so a change anywhere can break anything. In the right picture, each part talks to only a few neighbors.

**Common mistake:** confusing "split into many files" with "low coupling." Ten files that all import each other are still highly coupled.

### B3. Abstraction, Modularity and Information Hiding

| Idea | Meaning | Example |
|---|---|---|
| **Abstraction** | Show *what* something does, hide *how* | You call `service.restock(1, 10)` and do not care how SQL runs |
| **Modularity** | Split a system into parts with clear jobs | `models`, `storage`, `inventory` in Module 2 |
| **Information hiding** | Keep internal details private so they can change | The `_stock` attribute behind a property |

These three work together: modules hide details behind a clear interface, so each part can change without breaking the others.

### B4. DRY, KISS, YAGNI and Separation of Concerns

| Principle | Meaning | Violation | Fix |
|---|---|---|---|
| **DRY**: Don't Repeat Yourself | Every piece of knowledge lives in **one** place | The tax formula typed in 4 places | One function, one constant |
| **KISS**: Keep It Simple | Choose the simplest solution that works | A class hierarchy for two item types | A function or one class with a field |
| **YAGNI**: You Aren't Gonna Need It | Do not build for imagined future needs | A "plugin system" no one asked for | Build it when a real need appears |
| **Separation of concerns** | Each part handles one kind of job | A route that validates, queries and renders | Validation, data access and display in separate parts |

> **Design lens:** DRY and YAGNI pull in different directions. DRY says "remove duplication"; YAGNI says "do not add abstractions you do not need." A good rule: **tolerate duplication once, remove it the third time** (when you can see the real pattern).

**Common mistake:** over-applying DRY by merging two pieces of code that only *look* alike but change for different reasons.

### B5. SOLID with Python Examples

**SOLID** is five principles for object-oriented design. They apply to Python code, with or without classes.

#### S: Single Responsibility Principle

> A function or class should have **one reason to change**.

A route function that validates input, opens a database connection, runs SQL, clears the cache and builds flash messages has **five** reasons to change. See the before/after in section B8.

**Common mistake:** thinking "one responsibility" means "one line." It means one *reason to change*.

#### O: Open/Closed Principle

> Software should be **open for extension, closed for modification**: add new behavior without editing old, working code.

```python
from abc import ABC, abstractmethod
import csv
import io
import json


class Exporter(ABC):
    @abstractmethod
    def export(self, items):
        """Return the items as text."""


class CsvExporter(Exporter):
    def export(self, items):
        out = io.StringIO()
        writer = csv.DictWriter(out, fieldnames=["name", "price", "stock"])
        writer.writeheader()
        writer.writerows(items)
        return out.getvalue()


class JsonExporter(Exporter):
    def export(self, items):
        return json.dumps(items)


def export_items(items, exporter):
    return exporter.export(items)


items = [{"name": "rice", "price": 52.0, "stock": 20}]
print(export_items(items, JsonExporter()))
```

```text
[{"name": "rice", "price": 52.0, "stock": 20}]
```

To add an `XmlExporter`, you write a **new class**. `export_items` and the other exporters stay untouched. The opposite design is a long `if format == "csv": ... elif format == "json": ...` that you must edit every time a format is added.

**Common mistake:** building an abstract class for something that only has one version (that violates YAGNI). Introduce the abstraction when the **second** variant arrives.

#### L: Liskov Substitution Principle

> A **subclass must be usable anywhere its parent is**, without surprising the caller.

```python
class Item:
    def __init__(self, name, price, stock):
        self.name, self.price, self.stock = name, price, stock

    def sell(self, qty):
        self.stock -= qty
        return self.price * qty


class GiftCard(Item):
    def sell(self, qty):
        raise NotImplementedError("gift cards are sold at the cashier only")


def checkout(item, qty):
    return item.sell(qty)


print(checkout(Item("rice", 52.0, 5), 2))
checkout(GiftCard("card", 500.0, 10), 1)     # surprise!
```

```text
104.0
NotImplementedError: gift cards are sold at the cashier only
```

`checkout` works for every `Item` except `GiftCard`, so a `GiftCard` is **not** a true substitute. This is a hint that inheritance is the wrong tool: gift cards may need their own type and their own checkout path (**composition** over inheritance, as in Module 2).

**Common mistake:** a subclass that raises "not supported" for something the parent promises.

#### I: Interface Segregation Principle

> Prefer **small, focused interfaces** to one large one. Nobody should depend on methods they do not use.

In Python, interfaces can be described with `abc.ABC` or `typing.Protocol`. A `Protocol` describes the **shape** an object must have, with no inheritance needed:

```python
from typing import Protocol


class ItemReader(Protocol):
    def get(self, item_id): ...


class Cache(Protocol):
    def get(self, key): ...
    def set(self, key, value, ttl): ...
```

A function that only reads items needs `ItemReader`, not a giant `Database` interface that also has `delete_everything()`.

**Common mistake:** one huge "manager" class that every other class depends on.

#### D: Dependency Inversion Principle

> Depend on **abstractions**, not on concrete details. Pass dependencies **in**, instead of creating them inside.

```python
class ItemService:
    def __init__(self, repo: ItemReader, cache: Cache):
        self._repo = repo
        self._cache = cache

    def get_item(self, item_id):
        key = f"item:{item_id}"
        cached = self._cache.get(key)
        if cached is not None:
            return cached, "HIT"
        item = self._repo.get(item_id)
        if item is not None:
            self._cache.set(key, item, 60)
        return item, "MISS"
```

The service never says `redis.Redis(...)` or `pymysql.connect(...)`. The caller **injects** the real database and cache, or **fakes** in a test:

```python
class FakeRepo:
    def get(self, item_id):
        return {"id": item_id, "name": "Canned sardines"}


class FakeCache:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value, ttl):
        self.data[key] = value


service = ItemService(FakeRepo(), FakeCache())
print(service.get_item(1))
print(service.get_item(1))
```

```text
({'id': 1, 'name': 'Canned sardines'}, 'MISS')
({'id': 1, 'name': 'Canned sardines'}, 'HIT')
```

You just tested the cache-aside logic **without MySQL or Redis running**. That is the main payoff of dependency inversion: **testability**, plus the freedom to swap implementations (for example, a different cache) without touching the service.

**Common mistake:** creating the dependency inside the function (`r = redis.Redis(host="redis")` inside the route). The function is now welded to Redis and cannot be tested alone.

**SOLID at a glance:**

| Letter | Principle | One-line test |
|---|---|---|
| S | Single Responsibility | "Does this have more than one reason to change?" |
| O | Open/Closed | "Can I add a new case without editing old code?" |
| L | Liskov Substitution | "Can a subclass replace its parent anywhere?" |
| I | Interface Segregation | "Does anyone depend on methods they never use?" |
| D | Dependency Inversion | "Does it build its own dependencies, or receive them?" |

### B6. Code Smells

A **code smell** is a surface sign that the design may have a deeper problem. Smells are not bugs; the code works. They are **warnings** that change will be expensive.

| Smell | What it looks like | Related principle | In your midterm code, look for |
|---|---|---|---|
| **Long function** | A function you cannot read in one screen | SRP | A route with 30+ lines |
| **"God" file** | One file that does everything | Cohesion, SRP | An `app.py` with routes, SQL, cache and helpers |
| **Duplicated code** | The same logic copy-pasted | DRY | `get_connection()` plus `try/finally` repeated in every route |
| **Magic numbers** | Unexplained literal values | Readability, DRY | `10`, `60`, `100` typed directly |
| **SQL mixed into routes** | Query strings inside request handlers | Separation of concerns | `cursor.execute("SELECT ...")` inside `index()` |
| **Primitive obsession** | Passing loose strings and numbers instead of a small object | Abstraction | A function with 6 parameters (`name, price, stock, category_id, ...`) |
| **Shotgun surgery** | One small change forces edits in many places | Coupling, DRY | Changing the cache key format means editing 4 functions |

**How to find smells quickly:**

- **Read for size:** which functions are longer than one screen?
- **Search for repetition:** search the file for a function name or string and count how many times it appears.
- **Search for numbers:** look for literal numbers other than `0` and `1`.
- **Ask the change question:** "If the rule changes, how many places do I edit?"

### B7. Refactoring Basics

**Refactoring** means **changing the structure of code without changing what it does**. The rule is simple: **keep behavior the same, and check it after each tiny step**. (In Module 15 you will use automated tests for this check. For now, you compare the output before and after.)

| Technique | What you do | Fixes |
|---|---|---|
| **Extract function** | Move a block of code into a named function | Long function, duplication |
| **Rename** | Give a variable or function a name that says what it is | Unclear code (`p` becomes `price`) |
| **Move function** | Put a function in the module where it belongs | Low cohesion |
| **Introduce parameter object** | Replace many parameters with one small object | Primitive obsession |
| **Replace magic number with constant** | `LOW_STOCK_LIMIT = 5` | Magic numbers |

```python
# Before: primitive obsession
def add_item(name, price, stock, category_id):
    return f"added {name}"

# After: a parameter object
from dataclasses import dataclass


@dataclass
class ItemData:
    name: str
    price: float
    stock: int
    category_id: int


def add_item(data: ItemData):
    return f"added {data.name}"


print(add_item(ItemData("rice", 52.0, 20, 1)))
```

```text
added rice
```

**Common mistakes:**

- Refactoring and adding features in the same step. If something breaks, you cannot tell which change caused it.
- Making many changes without checking. **One change, one check, one commit.**

### B8. Before and After: A Midterm-Style Route

This route works. It looks like many midterm projects. Count its reasons to change.

**Before (smelly):**

```python
@app.route("/items/<int:item_id>/restock", methods=["POST"])
def restock(item_id):
    qty = request.form.get("qty", "")
    if not qty.isdigit() or int(qty) <= 0:
        flash("Quantity must be a positive whole number.", "error")
        return redirect(url_for("index"))
    conn = pymysql.connect(host="db", user="tindahan", password="secret",
                           database="sari_sari")
    cur = conn.cursor()
    cur.execute("UPDATE items SET stock = stock + %s WHERE id = %s",
                (int(qty), item_id))
    conn.commit()
    conn.close()
    r = redis.Redis(host="redis", port=6379)
    r.delete("item:" + str(item_id))
    if int(qty) > 100:
        flash("Big restock! Check the invoice.", "ok")
    flash("Restocked.", "ok")
    return redirect(url_for("index"))
```

| # | Smell | Principle | Why it hurts |
|---|---|---|---|
| 1 | Validation, SQL, caching and messages in one function | **SRP**, separation of concerns | Five reasons to change; cannot test one part alone |
| 2 | Hard-coded host, user and **password** in the code | Security, **DIP** | Secrets in Git; cannot change settings without editing code |
| 3 | `100` typed inline | Magic number | The meaning of the rule is hidden |
| 4 | New DB and Redis connections created inside the function | **DIP**, duplicated code | Welded to MySQL and Redis; cannot test without both |
| 5 | The key `"item:" + str(item_id)` is built by hand (also elsewhere) | DRY, shotgun surgery | A key format change means editing every route |

**After (cleaner):**

```python
BIG_RESTOCK_LIMIT = 100


def parse_quantity(text):
    """Return a positive int, or raise ValueError with a friendly message."""
    if not text.isdigit() or int(text) <= 0:
        raise ValueError("Quantity must be a positive whole number.")
    return int(text)


class ItemService:
    """Business rules for items. Collaborators are passed in (DIP)."""

    def __init__(self, repo, cache):
        self._repo = repo
        self._cache = cache

    def restock(self, item_id, quantity):
        """Add stock, clear the cache, and say whether it was a big restock."""
        self._repo.add_stock(item_id, quantity)
        self._cache.delete(f"item:{item_id}")
        return quantity > BIG_RESTOCK_LIMIT


@app.route("/items/<int:item_id>/restock", methods=["POST"])
def restock(item_id):
    try:
        quantity = parse_quantity(request.form.get("qty", ""))
    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("index"))
    if service.restock(item_id, quantity):
        flash("Big restock! Check the invoice.", "ok")
    flash("Restocked.", "ok")
    return redirect(url_for("index"))
```

What changed:

- The **route (controller)** only reads the request, calls the service, and chooses a response.
- `parse_quantity` is a small, testable function with one job.
- `ItemService` holds the rule, and receives its repository and cache **from outside**.
- The magic number became a named constant.
- Credentials are no longer in the function (the repository is created at startup from environment variables).

> You are **not** building this in Module 9. In Module 11 you will name these pieces (Repository and Service layer), and in Module 15 you will build them.

You can test the new pieces with fakes and no database at all:

```python
class FakeRepo:
    def __init__(self):
        self.stock = {1: 6}

    def add_stock(self, item_id, quantity):
        self.stock[item_id] += quantity


class FakeCache:
    def __init__(self):
        self.keys = {"item:1": "cached"}

    def delete(self, key):
        self.keys.pop(key, None)


repo, cache = FakeRepo(), FakeCache()
service = ItemService(repo, cache)
print(service.restock(1, 10), repo.stock[1], "item:1" in cache.keys)
print(service.restock(1, 150), repo.stock[1])
for text in ["5", "0", "abc", "-3"]:
    try:
        print(text, "->", parse_quantity(text))
    except ValueError as error:
        print(text, "->", error)
```

```text
False 16 False
True 166
5 -> 5
0 -> Quantity must be a positive whole number.
abc -> Quantity must be a positive whole number.
-3 -> Quantity must be a positive whole number.
```

### B9. Eight System Design Concepts Thread

No concept is implemented in this module. What principles do for them:

- **Caching:** when cache keys and invalidation live in **one** service (DRY), adding or changing caching touches one place.
- **Monitoring and async processing (Module 15):** these are far easier to add to code with clear seams, because you wrap or move one function instead of rewriting a tangled route.
- **Load balancing and statelessness:** services that receive their dependencies (DIP) and keep no hidden global state can be run in many copies.

---

## C. Analogies and Use Cases

### Analogies

**1. Single Responsibility is the roles in a well-run sari-sari store.**
If one person is the cashier, stockroom keeper, delivery rider, and bookkeeper at the same time, one busy afternoon breaks everything: the line is long, the shelves are empty, and the records are wrong. When each role has one job, you can replace or train one person without disrupting the others. High cohesion is also like arranging the shelf: drinks together, snacks together, so you know where to look.
*Design lesson: one clear job per part lowers the cost of change.*

**2. Dependency Inversion is the standard outlet, not a wire soldered to the wall.**
An electric fan has a **plug**. It does not build its own power plant. You can use it with any outlet, and swap in a generator during a brownout. If the fan's wire were soldered into one house's wall, it could never move or be tested somewhere else.
*Design lesson: receive your dependencies instead of building them; you gain flexibility and testability.*

**3. Liskov Substitution is the relief driver on a jeepney route.**
A relief driver should be able to take over the same route without the passengers noticing. If the substitute says, "I do not drive at night," the route plan breaks. A subclass that cannot do what its parent promises is a relief driver who refuses the route.
*Design lesson: substitutes must keep the original's promises.*

### Use Cases

**1. Online store adding payment methods.** The checkout first supports one method. Each new method (e-wallet, bank card) forces edits to a long `if/elif` in the same function and risks breaking old payments. With the **Open/Closed** approach, each payment method is its own class, so adding one does not touch the others.
*Design lesson: extension without modification keeps old features safe.*

**2. Ride-hailing surge pricing.** A pricing rule is copied into six files. When the rule changes, one copy is missed, and some riders are charged wrongly. This is **shotgun surgery** caused by duplication.
*Design lesson: knowledge in one place (DRY) means one change.*

**3. A school portal with one giant `app.py`.** Three developers all edit the same 1,500-line file and constantly cause merge conflicts, and nobody dares to touch the grading code. Splitting it into cohesive modules lets people work in parallel.
*Design lesson: a "god" file hurts teamwork as much as it hurts the code.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- Principles are tools for lowering the **cost of change**; each involves a trade-off.
- Aim for **high cohesion** (parts of a module belong together) and **low coupling** (few dependencies).
- **DRY, KISS, YAGNI** and **separation of concerns** keep code simple and focused.
- **SOLID:** one reason to change (S); extend without editing (O); substitutes keep promises (L); small interfaces (I); receive dependencies instead of creating them (D).
- A **code smell** is a warning sign (long function, god file, duplication, magic numbers, SQL in routes, primitive obsession, shotgun surgery), not a bug.
- **Refactor in tiny steps:** change structure, not behavior, and check after each step.
- Your **audit** names your own smells; the **fixes** wait until Module 15.

### FAQs

**1. Is SOLID only for Java and big companies?**
No. The ideas apply to Python functions and modules too. You do not need huge class hierarchies: a function that receives its dependencies and has one job already follows SRP and DIP.

**2. Does following principles mean I must create many classes and interfaces?**
No. That is the opposite problem (over-engineering, a YAGNI violation). Add structure when a real problem appears, such as duplication, a test you cannot write, or a second variant.

**3. Is a long function always a smell?**
Not always: a long list of simple, sequential steps can be fine. It becomes a smell when it mixes different kinds of work or you cannot describe it in one sentence.

**4. Should I fix my midterm code now?**
No. The audit only **identifies and proposes**. Fixing everything now would hide the evidence you need. The real refactor happens in Module 15, with MVC, an ORM and tests.

**5. How many smells do I really need?**
At least five, covering at least three different kinds, each with a specific location in your code. A shorter list of precise findings is better than a long list of vague ones.

**Next up:** In **Module 10** you will draw UML diagrams and an ERD, and start a design document for your final project.

---

## E. Guided Drills / Code Projects

> **This module is review-based.** The drills are concrete and checkable, and they use code you already have. Drills 1 and 2 are done **in class**; Drill 3 (the audit) is done **async during College Week**.

### Lab Session Plan

| Time | Activity | Where |
|---|---|---|
| 0:00 to 1:00 | Concepts and examples (sections B1 to B8) | In class |
| 1:00 to 1:50 | **Drill 1:** audit and refactor `messy_inventory.py` | In class (lab) |
| 1:50 to 2:40 | **Drill 2:** audit and refactor a messy Flask route | In class (lab) |
| 2:40 to 3:00 | Read the Drill 3 instructions; start collecting evidence | In class (lab) |
| College Week (Feb 15 to 19) | **Drill 3:** audit your midterm code | After class / async |

**Lab PC tips:** you only need Python and VS Code today, so no Docker is required; keep your midterm code on a flash drive or a cloud folder to continue at home.

### Drill 1 (Guided): Audit and Refactor `messy_inventory.py`

You kept this script untouched since Module 1. Now you know the words for what was wrong with it.

**Step 1.** Run it and save its output as the **baseline**.

```powershell
py messy_inventory.py > before.txt
```

```bash
python3 messy_inventory.py > before.txt
```

The output should be:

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

**Step 2.** Fill in this audit table in a text file `drill1_audit.txt`. A few cells are done for you.

| Smell | Where | Principle |
|---|---|---|
| Magic numbers `5` and `0.12` | Low-stock check; both receipts | Readability, DRY |
| Parallel lists `n`, `p`, `s` | Top of file | Primitive obsession, cohesion |
| Unclear names `n`, `p`, `s`, `i` | Everywhere | Readability |
| **You find:** repeated receipt code | ? | ? |
| **You find:** one block doing display, math and printing | ? | ? |

**Step 3.** Refactor in **small steps**. After **every** step, re-run and compare with the baseline. Keep the output identical.

| Step | Change | Technique |
|---|---|---|
| 3a | Define `TAX_RATE = 0.12` and `LOW_STOCK_LIMIT = 5` at the top and use them | Replace magic number with constant |
| 3b | Replace the three lists with **one list of dictionaries** (`name`, `price`, `stock`) | Introduce a better data structure |
| 3c | Move the inventory printing into `print_inventory(items)` | Extract function |
| 3d | Move the total calculation into `stock_value(items)` | Extract function |
| 3e | Replace both copy-pasted receipt blocks with one `print_receipt(item, quantity)` | Extract function (removes duplication) |

**How to compare after each step:**

```powershell
py messy_inventory.py > after.txt
fc before.txt after.txt
```

```text
FC: no differences encountered
```

```bash
python3 messy_inventory.py > after.txt
diff before.txt after.txt     # prints nothing when the files match
```

(Create both files the same way so their encoding matches.) Commit after every step that passes.

**Step 4.** Check your result against this reference solution:

```python
TAX_RATE = 0.12
LOW_STOCK_LIMIT = 5

items = [
    {"name": "rice", "price": 52.0, "stock": 20},
    {"name": "egg", "price": 9.0, "stock": 0},
    {"name": "salt", "price": 12.0, "stock": 5},
    {"name": "sugar", "price": 14.5, "stock": 3},
]


def print_inventory(items):
    print("INVENTORY")
    for item in items:
        print(item["name"], item["price"], item["stock"])
        if item["stock"] < LOW_STOCK_LIMIT:
            print("LOW!", item["name"])


def stock_value(items):
    return sum(item["price"] * item["stock"] for item in items)


def print_receipt(item, quantity):
    subtotal = item["price"] * quantity
    print("Receipt")
    print(item["name"], subtotal)
    print("TOTAL", subtotal + subtotal * TAX_RATE)


print_inventory(items)
print("Total:", stock_value(items))
print_receipt(items[1], 2)
print_receipt(items[3], 3)
```

**Checks:** the output matches `before.txt` exactly; the tax rate appears **once**; you can answer: *"What would I edit if the tax rate becomes 10%?"* (one line.)

### Drill 2 (Semi-Guided): Audit and Refactor a Flask Route

Use the **"before"** route from section B8.

**Part A: audit.** Fill in the missing cells.

| # | Smell | Principle violated | Your proposed fix |
|---|---|---|---|
| 1 | Validation, SQL, caching and messages in one function | ? | ? |
| 2 | Hard-coded credentials | ? | ? |
| 3 | `100` typed inline | ? | ? |
| 4 | Connections created inside the function | ? | ? |
| 5 | Cache key built by hand | ? | ? |

**Part B: refactor.** In a file `restock_refactor.py`, complete the starter. You are not running Flask here, only the logic, with fakes.

```python
BIG_RESTOCK_LIMIT = 100


def parse_quantity(text):
    """Return a positive int, or raise ValueError with a friendly message."""
    # TODO: raise ValueError("Quantity must be a positive whole number.")
    #       if text is not all digits or is 0; otherwise return int(text)
    ...


class ItemService:
    def __init__(self, repo, cache):
        # TODO: store repo and cache as private attributes
        ...

    def restock(self, item_id, quantity):
        # TODO: 1. call self._repo.add_stock(item_id, quantity)
        #       2. delete the cache key f"item:{item_id}"
        #       3. return True if quantity is above BIG_RESTOCK_LIMIT, else False
        ...
```

**Part C: test with fakes.** Add the `FakeRepo`, `FakeCache` and test lines from section B8 and run:

```powershell
py restock_refactor.py
```

Expected output:

```text
False 16 False
True 166
5 -> 5
0 -> Quantity must be a positive whole number.
abc -> Quantity must be a positive whole number.
-3 -> Quantity must be a positive whole number.
```

**Checks:** you tested the restock rule without MySQL, Redis or Flask. Explain in one sentence which principle makes that possible (**Dependency Inversion**).

### Drill 3 (Challenge): Audit Your Own Midterm Code — *async, College Week*

**Requirements.** Read your **own midterm project** and write an audit report. Do **not** change the code on your main branch.

**Acceptance criteria:**

- At least **5 findings**, covering at least **3 different kinds** of smell.
- Every finding has: a **number**, the **smell**, a **specific location** (file and function, or line numbers), the **principle violated**, **why it hurts** (the consequence of a change), and a **proposed fix** using a named refactoring or technique.
- At least **one** finding shows a short **before and after** code snippet (you may write the "after" by hand).
- At least **two** findings come from your `PAIN_POINTS.md`, now renamed with proper terms.
- A short **priority** section: which 3 findings you would fix first, and why.
- The report is **1 to 2 pages** and saved as `docs/AUDIT.md` in your repository.

**Report template (copy and fill in):**

~~~markdown
# Audit Report: <your project name>

## Scope
Files reviewed: app.py, templates/, docker-compose.yml (list yours)

## Findings
| # | Smell | Location | Principle violated | Why it hurts | Proposed fix |
|---|---|---|---|---|---|
| 1 | Duplicated code | app.py: index(), add_item(), edit_item(), delete_item() | DRY | Connection logic copied 4 times; a settings change means 4 edits | Extract one helper / repository |
| 2 | ... | ... | ... | ... | ... |

## Before / After (one example)
(Short code snippet pair)

## Priority
1. Finding #_ because ...
2. Finding #_ because ...
3. Finding #_ because ...
~~~

**Tools for finding evidence:**

```powershell
Select-String -Path app.py -Pattern "get_connection" | Measure-Object
Select-String -Path app.py -Pattern "cursor.execute"
Select-String -Path app.py -Pattern "\b(10|60|100)\b"
```

```bash
grep -c "get_connection" app.py
grep -n "cursor.execute" app.py
grep -nE "\b(10|60|100)\b" app.py
```

(In VS Code you can also select a function name to see how many times it is used.)

### Graded Deliverable: Audit Report

| Item | Details |
|---|---|
| Output | **Audit report** (1 to 2 pages) |
| Contents | `docs/AUDIT.md` in your project repository, meeting every acceptance criterion in Drill 3 |
| Due | At the start of your first **Module 10** meeting (week of Feb 22 to 27), unless your instructor sets a different time. The work is done async during College Week |
| Submission | Repository URL (with the file path) on the learning platform |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Number and variety of findings | 20 | At least 5 findings; at least 3 different smell types |
| Evidence and location | 20 | Each finding names a specific file and function or line range |
| Correct principle | 20 | The principle named for each finding is genuinely violated, and the reasoning is explained |
| Fix quality | 15 | Fixes are specific and realistic; named refactorings or techniques are used correctly |
| Before/after example | 10 | One clear, correct snippet pair |
| Priority and reflection | 10 | Top 3 chosen with sound reasons tied to cost of change |
| Clarity and format | 5 | 1 to 2 pages; easy to scan; follows the template |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Output after refactoring differs from the baseline | You changed behavior (spacing, order, rounding) while restructuring | Undo the last step; use `fc` or `diff` to find the exact differing line |
| `NameError: name 'TAX_RATE' is not defined` | Constant defined below the code that uses it, or in another file | Define constants at the top of the module; import them if they live elsewhere |
| `TypeError: print_receipt() missing 1 required positional argument` | Function signature changed but one call was not updated | Search for every call of the function and update them all |
| `fc` reports differences that you cannot see | Files created with different encodings (for example, one from a terminal redirect and one from an editor) | Create both files the same way, using `>` for both |
| `KeyError: 'name'` after switching to a list of dictionaries | Typo in a key, or some items missing a field | Check the key spelling; print one item to inspect it |
| You cannot decide which principle a smell breaks | Smells often break more than one | Use the table in section B6; pick the one that best explains the **cost of change** |
| Audit report is too vague ("code is messy") | No location or consequence | Add file and function names, and complete the sentence "If X changes, then I must ..." |
| Refactor "worked" but tests or the app now crash | Several changes made in one step | Go back to the last commit; redo in smaller steps, one commit per step |
| Circular import error when moving functions into new files | Two modules import each other | Move the shared piece into a third module that both import (a preview of Module 11 structure) |

### Stretch Goal (optional)

Install a linter and compare it with your manual audit. Run it on your midterm code and write a short note about what it found that you missed, and what you found that it could not.

```powershell
pip install flake8
flake8 app.py
```

Linters mostly find **style** problems (line length, unused imports). They cannot judge design problems such as low cohesion or shotgun surgery, which is why your own reading matters.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** Which module has the **highest cohesion**?

- A. `utils.py` with tax math, CSV parsing, date formatting and Redis helpers
- B. `storage.py` with only `load_items()` and `save_items()`
- C. `helpers.py` with `send_email()` and `restock()`
- D. `app.py` with every route, every SQL query and every template filter

**Correct Answer: B**
Its functions all belong to the same job (saving and loading). A and C are "bags of unrelated functions," and D is a god file.

---

**Question 2.** The tax rate `0.12` is typed inside four different functions. Which principle does this violate most directly, and what is the simplest fix?

- A. KISS; remove two of the functions
- B. Liskov Substitution; create a subclass
- C. DRY; define one named constant (`TAX_RATE`) and use it everywhere
- D. YAGNI; delete the tax calculation

**Correct Answer: C**
The same knowledge is repeated in several places, so a change means four edits. B is unrelated, because there is no subclass involved.

---

**Question 3.** What does this code violate?

```python
def create_order(item_id, qty):
    db = pymysql.connect(host="db", user="root", password="secret", database="shop")
    cache = redis.Redis(host="redis")
    ...
```

- A. Open/Closed, because it uses two libraries
- B. Interface Segregation, because it has two parameters
- C. Single Responsibility only, and nothing else
- D. Dependency Inversion, because the function builds its own concrete dependencies instead of receiving them

**Correct Answer: D**
The function is welded to MySQL and Redis, so it cannot be tested or reused with other implementations. C is partly true (it likely also does too much), but D is the most direct violation and it also hard-codes a secret.

---

**Question 4.** A new export format (XML) must be added. Which design follows the **Open/Closed Principle**?

- A. Add a new `XmlExporter` class with the same `export` method, without editing the existing exporters
- B. Copy the CSV exporter function and edit the copy
- C. Add another `elif format == "xml":` branch to a long function
- D. Rewrite all exporters in one new file

**Correct Answer: A**
A new class extends behavior while leaving working code untouched. C is the usual violation: each new format modifies old code and risks breaking it.

---

**Question 5.** A subclass `GiftCard(Item)` raises `NotImplementedError` in `sell()`, and `checkout(item, qty)` calls `item.sell(qty)` for every item. Which statement is correct?

- A. This is fine because Python allows overriding
- B. The design violates the Liskov Substitution Principle, because a `GiftCard` cannot be used wherever an `Item` is expected
- C. This is a magic number smell
- D. This proves that inheritance is always better than composition

**Correct Answer: B**
`checkout` works for every `Item` except `GiftCard`, so the subclass breaks the parent's promise. A is true but beside the point: Python permits it, and the issue is the design.

---

**Question 6.** (Design reasoning) A teammate wants to create an abstract `Exporter` base class and a plugin system "in case we need 20 export formats later." The project has exactly one export format. What is the best advice?

- A. Build it now; it is always better to be ready
- B. Delete the export feature
- C. Keep it simple until a **second** format actually appears, then introduce the abstraction (YAGNI), because unneeded structure also costs time to read and maintain
- D. Use as many design patterns as possible

**Correct Answer: C**
Principles are trade-offs: structure has a cost, so add it when a real need shows the shape of the abstraction. A is tempting because it sounds careful, but guessing the future often produces the wrong abstraction.

---

**Question 7.** (Short scenario) Your team changes the format of a Redis cache key from `item:42` to `shop:item:42`. Tests pass, but the site shows stale prices for hours. The key string was written by hand in five different functions, and one was missed. Name the smell and the fix.

**Model Answer:** This is **shotgun surgery** caused by **duplicated knowledge** (a DRY violation): one decision, the key format, is spread across many places. The fix is to put the format in **one function** (for example, `item_key(item_id)`) or in one service that owns all caching, and call it from every place. A change then needs one edit.

---

**Question 8.** (Short scenario) You are asked to write one function that exports items as CSV, JSON and XML depending on a `format` text argument, with a long `if/elif`. Another developer suggests classes with a common `export()` method. In one or two sentences, explain the trade-off.

**Model Answer:** The `if/elif` is simple and fine for two formats (KISS), but each new format edits the same function and risks old ones, which violates Open/Closed. Separate exporter classes cost more code up front, but adding a format means adding a class without touching working ones. The classes become worth it as formats multiply.
