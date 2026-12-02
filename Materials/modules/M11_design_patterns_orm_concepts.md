# Module 11 — Design Patterns in Python; ORM Concepts

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 11 of 16 (Pre-final term) |
| Calendar window | Week 11, Mar 1 to 6 |
| Meetings | 2 meetings of about 3 hours each |
| Meeting split | **Meeting 1:** what a pattern is; creational, structural and behavioral patterns in Python. **Meeting 2:** Repository, Service layer, ORM concepts and SQLAlchemy preview |
| Estimated study time | About 6 hours in class + 3 to 4 hours after class |
| Tools needed | Python 3.12+, VS Code, a virtual environment, `pip install sqlalchemy` (SQLAlchemy 2.x). Your audit report (Module 9) and design document (Module 10) |
| Focus of this module | **Names and trade-offs.** You learn a shared vocabulary of solutions, then decide which 2 to 3 your final project needs. The ORM is a **preview**: you build with it in Module 15 |

### Learning Objectives

By the end of this module, you will be able to:

1. **Explain** what a design pattern is, and **why** a pattern is a trade-off and not a rule.
2. **Implement** simple versions of Factory, Strategy, Observer, Adapter, Facade and a caching decorator in Python.
3. **Build** a Repository and a Service layer, and **test** the service with fake collaborators.
4. **Describe** what an ORM does, and **write** a SQLAlchemy 2.0 model with a relationship and a `select()` query.
5. **Identify** the N+1 query problem, and **choose** 2 to 3 patterns for your final project with a written justification.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Classes, composition vs. inheritance, modules | Module 2 |
| Midterm project in one file, raw SQL, and your pain points | Modules 4 to 8 |
| SOLID, Dependency Inversion, code smells, your audit report | Module 9 |
| Class diagram, ERD, M:N junction tables, design document | Module 10 |
| Redis cache-aside, cache key invalidation | Module 7 |

### What You Will Produce

A **pattern plan** added to your design document: 2 to 3 patterns for your **final project**, with the problem each solves (linked to your audit), where it will live in your code, and the trade-offs. Along the way you will write small working examples and run a short SQLAlchemy experiment.

---

## B. Main Lesson

### B1. What Is a Design Pattern?

A **design pattern** is a **named, reusable solution to a common design problem**, together with its trade-offs. Patterns give developers a **shared vocabulary**: saying "use a Repository here" replaces a ten-minute explanation.

| A pattern **is** | A pattern is **not** |
|---|---|
| A proven way to organize code around a recurring problem | A library you install |
| A trade-off (it solves one problem and adds some complexity) | A rule you must always follow |
| A vocabulary for design conversations | A way to make a small program look serious |

> **Design lens:** patterns usually appear as the answer to **pain**. If you cannot name the pain a pattern removes (duplicated code, hard-to-test logic, edits in many places), do not use the pattern. That is the YAGNI rule from Module 9.

**Python note.** Many classic patterns were written for languages without first-class functions. In Python, **functions are objects**, **modules are singletons**, and **decorators** exist in the language. So several patterns shrink to a few lines (a Strategy can just be a function), which is a good thing.

**Common mistake:** adding a pattern "because it looks professional." Every pattern costs reading time. Use it only when it removes a real problem.

### B2. Creational Patterns

**Creational** patterns deal with **how objects are created**.

#### Factory

> A **Factory** creates the right object (or function) for a given **type name**, so callers do not need `if/elif` chains.

```python
import csv
import io
import json


def export_csv(items):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=["name", "price", "stock"],
                            lineterminator="\n")
    writer.writeheader()
    writer.writerows(items)
    return out.getvalue()


def export_json(items):
    return json.dumps(items)


EXPORTERS = {"csv": export_csv, "json": export_json}


def get_exporter(kind):
    """Factory: return the exporter function for a format name."""
    try:
        return EXPORTERS[kind]
    except KeyError:
        raise ValueError(f"Unknown export format: {kind}") from None


data = [{"name": "rice", "price": 52.0, "stock": 20}]
print(get_exporter("json")(data))
```

```text
[{"name": "rice", "price": 52.0, "stock": 20}]
```

To add XML, you add one function and one dictionary entry. This is the **Open/Closed** idea from Module 9.

*Common mistake:* a Factory with no real choice to make. If you only ever create one kind of thing, call it directly.

#### Singleton

> A **Singleton** guarantees that **only one instance** of something exists.

In Java, this needs a special class. In Python, a **module-level object is already a singleton**: Python imports a module once and shares it.

```python
# settings.py
import os

DB_HOST = os.environ.get("DB_HOST", "localhost")
CACHE_TTL_SECONDS = 60
```

Every file that runs `import settings` shares the same values. Use this instead of writing a Singleton class.

> **Design lens:** a hidden global can also be a trap: code that reads a global is harder to test (a Dependency Inversion problem). Prefer **passing** the object in; use module-level objects for **configuration** and truly shared resources.

#### Builder (brief)

> A **Builder** assembles a complex object **step by step** when the constructor would need many optional arguments.

In Python you often need no Builder: **keyword arguments with defaults** do the same job (`export(items, header=True, delimiter=",")`). Remember the name; you will meet it in libraries (for example, query builders).

### B3. Structural Patterns

**Structural** patterns deal with **how classes and objects are composed**.

#### Adapter

> An **Adapter** wraps a third-party object so that it matches **your own** interface.

Your service should not depend on the Redis library directly. Define the small interface your code needs, and adapt Redis to it:

```python
from typing import Protocol


class Cache(Protocol):
    def get(self, key): ...
    def set(self, key, value, ttl): ...
    def delete(self, key): ...


class RedisCache:
    """Adapter: wraps a redis-py client behind our Cache interface."""

    def __init__(self, client):
        self._client = client

    def get(self, key):
        return self._client.get(key)

    def set(self, key, value, ttl):
        self._client.set(key, value, ex=ttl)

    def delete(self, key):
        self._client.delete(key)


class DictCache:
    """A second adapter, handy for tests."""

    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value, ttl):
        self.data[key] = value

    def delete(self, key):
        self.data.pop(key, None)
```

Now the service talks to `Cache`, and you can swap Redis for `DictCache` (in tests) without editing the service. This is **Dependency Inversion** (Module 9) in practice, and it fixes the pain point "Redis calls are scattered everywhere."

#### Facade

> A **Facade** gives **one simple interface** over a complicated subsystem.

A "checkout" involves stock rules, cache clearing, notifications and a receipt. A facade offers a single `checkout(item_id, quantity)` and hides the rest. The route calls one method.

*Common mistake:* a Facade that grows into a "god" class doing everything. It should **delegate**, not contain the logic.

#### Decorator (the pattern) vs. `@decorator` (the syntax)

The **Decorator pattern** adds behavior to an object by **wrapping** it. Python's `@decorator` syntax is a convenient way to wrap **functions**. A caching decorator is a good example:

```python
import functools
import time


def cached(ttl_seconds, clock=time.monotonic):
    """Remember results for ttl_seconds."""
    def decorator(func):
        store = {}

        @functools.wraps(func)
        def wrapper(*args):
            now = clock()
            if args in store and now - store[args][1] < ttl_seconds:
                return store[args][0]
            value = func(*args)
            store[args] = (value, now)
            return value
        return wrapper
    return decorator


@cached(ttl_seconds=60)
def slow_lookup(item_id):
    ...   # imagine a database query here
```

The function body does not change. The decorator adds the caching around it. (This version caches **in memory inside one process**; it is not a replacement for Redis when you run several containers.)

| Pattern | Problem it solves | Python shortcut |
|---|---|---|
| Adapter | Third-party API does not match your interface | A small wrapper class |
| Facade | Callers must know many steps | A class or function that delegates |
| Decorator | Add behavior without changing the original | `@decorator` on functions |

### B4. Behavioral Patterns

**Behavioral** patterns deal with **how objects communicate and share work**.

#### Strategy

> A **Strategy** lets you **swap an algorithm** at runtime. In Python, the strategies are usually just **functions**.

```python
def regular(price, qty):
    return price * qty


def senior_discount(price, qty):
    return price * qty * 0.80


def bulk_discount(price, qty):
    return price * qty * (0.90 if qty >= 10 else 1.0)


def total_for(price, qty, pricing=regular):
    return pricing(price, qty)


print(total_for(25.0, 12))
print(total_for(25.0, 12, pricing=senior_discount))
print(total_for(25.0, 12, pricing=bulk_discount))
```

```text
300.0
240.0
270.0
```

`total_for` never changes when a new pricing rule is added. You pass a new function.

#### Observer

> An **Observer** setup lets objects **subscribe** to an event and be **notified** when it happens, without the publisher knowing who they are.

```python
class StockEvents:
    def __init__(self):
        self._subscribers = []

    def subscribe(self, callback):
        self._subscribers.append(callback)

    def publish(self, item_name, stock):
        for callback in self._subscribers:
            callback(item_name, stock)


events = StockEvents()
events.subscribe(lambda name, stock: print(f"[log] {name} now has {stock}"))
events.subscribe(
    lambda name, stock: print(f"[alert] restock {name}!") if stock <= 5 else None
)

events.publish("Bottled water", 12)
events.publish("Canned sardines", 3)
```

```text
[log] Bottled water now has 12
[log] Canned sardines now has 3
[alert] restock Canned sardines!
```

The code that changes stock only calls `publish`. Adding an SMS alert later means adding a **subscriber**, not editing the stock code.

| Pattern | Problem it solves | Python shortcut |
|---|---|---|
| Strategy | Many interchangeable algorithms | Pass a function |
| Observer | Many parts need to react to one event | A list of callbacks |

**Common mistake:** an Observer whose subscribers silently fail, or that depend on a particular order. Keep subscribers small and independent.

### B5. Application-Level Patterns: Repository and Service Layer

These two patterns directly answer your **midterm pain points** (SQL in routes, logic mixed with HTML, untestable code).

#### Repository

> A **Repository** hides **how data is stored** behind a simple interface. Callers ask for "the item with id 1" and do not know whether it comes from MySQL, an ORM or a list.

```python
class InMemoryItemRepository:
    def __init__(self, items):
        self._items = {item["id"]: dict(item) for item in items}

    def get(self, item_id):
        item = self._items.get(item_id)
        return dict(item) if item else None

    def add_stock(self, item_id, quantity):
        self._items[item_id]["stock"] += quantity

    def remove_stock(self, item_id, quantity):
        self._items[item_id]["stock"] -= quantity
```

A real `MySqlItemRepository` would have the **same method names** and run SQL inside them. All SQL lives in **one** place (that fixes "raw SQL strings scattered in `app.py`").

#### Service layer

> A **Service layer** holds the **business rules** ("you cannot sell more than you have"), separate from routes and from data access.

```python
class OutOfStockError(Exception):
    pass


class ItemService:
    def __init__(self, repo, cache, events=None):
        self._repo = repo
        self._cache = cache
        self._events = events

    def restock(self, item_id, quantity):
        self._repo.add_stock(item_id, quantity)
        self._cache.delete(f"item:{item_id}")

    def sell(self, item_id, quantity):
        item = self._repo.get(item_id)
        if item is None:
            raise LookupError(f"item {item_id} not found")
        if quantity > item["stock"]:
            raise OutOfStockError(f"only {item['stock']} left")
        self._repo.remove_stock(item_id, quantity)
        self._cache.delete(f"item:{item_id}")
        remaining = item["stock"] - quantity
        if self._events and remaining <= 5:
            self._events(item["name"], remaining)
        return item["price"] * quantity
```

Because the service receives `repo`, `cache` and `events` **from outside**, you can test it with fakes and no database:

```python
repo = InMemoryItemRepository(
    [{"id": 1, "name": "Canned sardines", "price": 25.0, "stock": 8}])
cache = DictCache()
cache.set("item:1", "stale", 60)
alerts = []
service = ItemService(repo, cache,
                      events=lambda name, left: alerts.append((name, left)))

print(service.sell(1, 5))
print("cache cleared:", cache.get("item:1") is None, "alerts:", alerts)
try:
    service.sell(1, 10)
except OutOfStockError as error:
    print("Error:", error)
```

```text
125.0
cache cleared: True alerts: [('Canned sardines', 3)]
Error: only 3 left
```

#### How the patterns fix typical midterm pain points

| Midterm pain point | Pattern(s) | Why it helps |
|---|---|---|
| Raw SQL strings inside routes | **Repository** | All data access in one place |
| Validation, SQL and caching mixed in a route | **Service layer** | Routes only handle HTTP; rules live in services |
| Redis calls scattered; cache keys typed by hand | **Adapter** + Service | One cache interface and one key format |
| Cannot test without MySQL and Redis | Repository + Adapter + dependency injection | Use fakes in tests |
| A change to pricing rules edits old code | **Strategy** | New rule = new function |
| Many things must happen when stock changes | **Observer** | Add subscribers without editing the stock code |

```mermaid
flowchart LR
    R[Route<br/>controller] --> S[ItemService]
    S --> P[(ItemRepository)]
    S --> C[(Cache adapter)]
    P --> D[MySQL]
    C --> X[Redis]
```

> **Design lens:** this layered picture is the heart of the Module 15 refactor. Routes at the top, rules in the middle, storage at the bottom, and dependencies pointing **downward through interfaces**.

### B6. Choosing (and Not Choosing) Patterns

Use this decision table before adding a pattern:

| Ask yourself | If yes |
|---|---|
| Is there a **real pain** in my code that I can point at (an audit finding)? | The pattern may help; name the finding |
| Would a **plain function or module** solve it? | Use the function (KISS) |
| Do I have **more than one** variant now (formats, prices, storage)? | Strategy or Factory is justified |
| Do I need to **test** this without the database or Redis? | Repository, Adapter and dependency injection |
| Will adding it make the code **longer and harder to read** without removing a problem? | Do not add it (YAGNI) |

**Your final project requires at least 2 patterns, each with a written justification.** The strongest justifications start from **your own audit report**, for example: *"Finding 3: cache keys are typed by hand in 5 places (DRY, shotgun surgery). The Adapter plus Service layer puts the key format and cache calls in one place."*

**Common mistakes:**

- Choosing patterns first, then looking for a place to use them.
- Using five patterns in a small project. Two or three, well justified, beat five decorative ones.
- Naming a class `Factory` or `Manager` when it does not actually follow the pattern.

### B7. ORM Concepts (Preview of the Final Term)

An **ORM** (Object-Relational Mapper) **maps classes to tables and objects to rows**, so you work with Python objects instead of writing SQL strings.

| Raw SQL (midterm) | ORM (final) |
|---|---|
| `cursor.execute("SELECT * FROM items WHERE id = %s", (1,))` | `session.get(Item, 1)` |
| You write `INSERT` and `UPDATE` statements | You change attributes, then `commit()` |
| Rows come back as dictionaries | Rows come back as **objects** with methods |
| Schema lives in `schema.sql` | Schema is described by **model classes** and evolved by **migrations** |

You are **not** using the ORM in your midterm project, and you will adopt it in Module 15. This is a short preview with a **runnable experiment** that needs no Docker or database server: it uses an in-memory SQLite database. (Your final project will use MySQL, and only the connection string changes.)

#### SQLAlchemy 2.0 style: models

```python
from sqlalchemy import ForeignKey, String, create_engine, select
from sqlalchemy.orm import (DeclarativeBase, Mapped, Session, mapped_column,
                            relationship)


class Base(DeclarativeBase):
    pass


class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)
    items: Mapped[list["Item"]] = relationship(back_populates="category")


class Item(Base):
    __tablename__ = "items"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    price: Mapped[float]
    stock: Mapped[int] = mapped_column(default=0)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    category: Mapped["Category"] = relationship(back_populates="items")

    def __repr__(self):
        return f"Item(id={self.id}, name={self.name!r}, stock={self.stock})"
```

| Piece | Meaning |
|---|---|
| `Mapped[int]` | The Python type of the column (a type hint that SQLAlchemy understands) |
| `mapped_column(...)` | Column settings: primary key, length, default, unique |
| `ForeignKey("categories.id")` | The foreign key column |
| `relationship(back_populates=...)` | A **Python-side link**: `category.items` lists items; `item.category` gives the category |
| `Base.metadata.create_all(engine)` | Creates the tables (in the final project, **migrations** do this) |

#### Session and queries

A **Session** is a workspace that tracks the objects you load or add, and saves changes when you call `commit()`.

```python
engine = create_engine("sqlite:///:memory:")
Base.metadata.create_all(engine)

with Session(engine) as session:
    drinks = Category(name="Drinks")
    canned = Category(name="Canned goods")
    session.add_all([
        drinks, canned,
        Item(name="Bottled water", price=20.0, stock=0, category=drinks),
        Item(name="Iced tea", price=15.0, stock=30, category=drinks),
        Item(name="Canned sardines", price=25.0, stock=6, category=canned),
    ])
    session.commit()

    low = session.scalars(
        select(Item).where(Item.stock <= 10).order_by(Item.name)
    ).all()
    print(low)

    item = session.get(Item, 1)
    item.stock += 10
    session.commit()
    print(session.get(Item, 1))
```

```text
[Item(id=1, name='Bottled water', stock=0), Item(id=3, name='Canned sardines', stock=6)]
Item(id=1, name='Bottled water', stock=10)
```

Notice: there is **no SQL string** and **no `%s`**. Values are still sent as **bound parameters**, so queries stay safe from SQL injection.

#### Relationships

| Relationship | How to model it | Example |
|---|---|---|
| **One-to-many** | A `ForeignKey` on the "many" side and `relationship()` on both sides | `Category.items` and `Item.category` |
| **Many-to-many** | An **association table** with two foreign keys, plus `relationship(secondary=...)` | Items and suppliers |

```python
from sqlalchemy import Column, ForeignKey, Table

item_suppliers = Table(
    "item_suppliers", Base.metadata,
    Column("item_id", ForeignKey("items.id"), primary_key=True),
    Column("supplier_id", ForeignKey("suppliers.id"), primary_key=True),
)

# in class Item:
#     suppliers: Mapped[list["Supplier"]] = relationship(
#         secondary=item_suppliers, back_populates="items")
# in class Supplier:
#     items: Mapped[list["Item"]] = relationship(
#         secondary=item_suppliers, back_populates="suppliers")
```

This is the **junction table** from your Module 10 ERD, written as code.

#### Lazy vs. eager loading and the N+1 problem

By default, a relationship is **lazy**: related rows are loaded **only when you first touch them**. That is convenient, but it hides a trap.

**The N+1 problem:** you load **N parents** with 1 query, then loop over them and touch a relationship, causing **N more queries** (one per parent).

```python
from sqlalchemy import event, select
from sqlalchemy.orm import selectinload

count = {"n": 0}


@event.listens_for(engine, "before_cursor_execute")
def count_queries(conn, cursor, statement, parameters, context, executemany):
    count["n"] += 1


# Lazy loading: 1 query for categories + 1 per category
session.expire_all()
count["n"] = 0
for cat in session.scalars(select(Category)).all():
    _ = [i.name for i in cat.items]
print("N+1 queries:", count["n"])

# Eager loading: items are fetched in one extra query
session.expire_all()
count["n"] = 0
for cat in session.scalars(
        select(Category).options(selectinload(Category.items))).all():
    _ = [i.name for i in cat.items]
print("eager queries:", count["n"])
```

```text
N+1 queries: 3
eager queries: 2
```

With 2 categories, lazy loading ran 3 queries (1 + 2). With 2,000 categories it would run 2,001, and your page would crawl. **Eager loading** (`selectinload`) fixes it by loading all the children in one extra query. The fix is one line; **seeing** the problem is the skill.

> **Design lens (ORM trade-offs):** an ORM gives **faster development**, **safer queries** and **code that matches your class diagram**, but it **hides the SQL**. The cost is performance traps like N+1, and the need to understand what SQL your code generates. Use `echo=True` on the engine (or a query counter) to look at it.

#### Migrations: Alembic and Flask-Migrate

When your models change (a new column), the database must change too, **without losing data**. A **migration** is a small versioned script that describes one schema change. **Alembic** is the migration tool for SQLAlchemy, and **Flask-Migrate** connects it to Flask. You will run these commands in Module 15:

| Command | What it does |
|---|---|
| `flask --app app db init` | Creates the `migrations/` folder (once) |
| `flask --app app db migrate -m "add suppliers"` | Compares your models with the database and writes a migration script |
| `flask --app app db upgrade` | Applies the migration to the database |

Migration scripts are plain files, so they go **into Git**. That fixes the midterm pain point "schema changes need `down -v` and lose all data."

#### Read replicas (brief)

A **read replica** is a copy of the database used only for reading. An ORM setup can send reads to the replica and writes to the primary database. Replication has trade-offs (**replication lag**: the copy may be slightly behind), and you will analyze it in Module 12.

### B8. Eight System Design Concepts Thread

| Concept | Link in this module | Level |
|---|---|---|
| **Caching** | The Adapter and the caching decorator show where cache code can live; the Service layer owns invalidation | Reinforces Module 7 (implemented) |
| **Replication** | Read replicas and replication lag, in the ORM section | **Analyze** (ADR in Modules 12 to 14) |
| **Async processing** | The Observer pattern is a first step toward event-driven work; background jobs come in Module 15 as a stretch | Concept preview |
| **Monitoring** | Services that raise clear errors and emit events are easy to log and time | Implemented in Module 15 |

No new concept is implemented in this module.

---

## C. Analogies and Use Cases

### Analogies

**1. Strategy is the choice of payment at the sari-sari counter.**
Cash, GCash, "utang" (credit) or a senior discount: the cashier's steps (ring up, total, give change) stay the same, and only the **payment rule** changes. The counter does not need a new cash register for every payment type.
*Design lesson: keep the process fixed and make the changing rule swappable.*

**2. A Repository is the tindera who fetches items from the storeroom.**
You ask, "isang lata ng sardinas," and she brings it. You do not need to know whether it is on the third shelf or in a box in the back. If she reorganizes the storeroom, your request does not change.
*Design lesson: ask for what you want and hide where and how it is stored.*

**3. Observer is the barangay announcement system.**
When a typhoon warning is issued, the hall does not call each house by name. It broadcasts, and any household that subscribed (listens) reacts. Adding a new listener does not change how the announcement is made.
*Design lesson: let the publisher announce, and let subscribers decide what to do.*

### Use Cases

**1. Online store with several payment methods.** A new e-wallet arrives. With **Strategy**, the team adds one function. Without it, the checkout has a growing `if/elif` that every release touches.
*Design lesson: patterns turn "change old code" into "add new code."*

**2. A school portal that moves from one database to another.** All data access is behind **Repositories**, so only those classes change. Routes and business rules stay the same.
*Design lesson: isolating storage details makes big changes smaller.*

**3. Ride-hailing app notifications.** When a trip is accepted, the app must notify the rider, update the driver's status, and log the event. With **Observer**, each of those is a subscriber, and the trip code just announces "trip accepted."
*Design lesson: decouple the cause from its reactions.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- A **pattern** is a named solution with trade-offs and a shared vocabulary, not a rule.
- Use a pattern only to remove a **real pain**. Prefer a plain function when it is enough (KISS, YAGNI).
- In Python, **modules are singletons**, **functions can be strategies**, and `@decorator` wraps functions.
- **Factory** chooses what to create; **Adapter** matches a third-party API to your interface; **Facade** simplifies a subsystem; **Strategy** swaps algorithms; **Observer** broadcasts events.
- **Repository** hides data storage; **Service layer** holds business rules; together with dependency injection they make code **testable**.
- An **ORM** maps classes to tables and objects to rows; SQLAlchemy 2.0 uses `Mapped`, `mapped_column`, `select()` and a `Session`.
- **N+1** means one query per parent row; fix it with eager loading (`selectinload`).
- **Migrations** (Alembic / Flask-Migrate) evolve the schema safely and live in Git.
- Your final project needs **at least 2 patterns, with justification**.

### FAQs

**1. Do I need to memorize all 23 classic patterns?**
No. This course uses about a dozen ideas, and you need to understand why each one exists. Knowing the **problem** matters more than the **name**.

**2. Is the ORM replacing SQL? Do I still need to know SQL?**
Yes, you still need SQL. The ORM generates SQL for you, and when something is slow or wrong you need to read that SQL and understand it. Your midterm raw SQL experience is what makes you a better ORM user.

**3. Why not use the ORM for my midterm project?**
The course builds on purpose in layers: you first feel the pain of raw SQL in routes (Module 8), then learn the names for it (Module 9), and then fix it with the ORM and patterns in Module 15.

**4. When should I use a class instead of a function for a Strategy?**
Use a function when the strategy is just a calculation. Use a class when the strategy needs its own **data or state** (for example, a discount strategy with a configurable percentage).

**5. My SQLAlchemy code shows `ArgumentError` or a `mapped_column` error. What should I check?**
Check that you import `DeclarativeBase`, `Mapped` and `mapped_column` from `sqlalchemy.orm`, that every model has a `__tablename__` and a primary key, and that `Mapped[...]` annotations are written correctly (for example, `Mapped[list["Item"]]` for a relationship).

**Next up:** In **Module 12** you will plan and scale: the Final Project Proposal, and a deeper look at the eight system design concepts.

---

## E. Guided Drills / Code Projects

> **This module is lab-first.** Drills 1 and 2 are done **in class**. Drill 3 (the pattern plan) is **after class**.

### Lab Session Plan

| Meeting | Time | Activity | Where |
|---|---|---|---|
| **1** | 0:00 to 0:50 | Concepts: patterns, creational, structural, behavioral | In class |
| **1** | 0:50 to 2:50 | **Drill 1:** write `patterns_demo.py` | In class (lab) |
| **1** | 2:50 to 3:00 | Commit | In class (lab) |
| **2** | 0:00 to 0:50 | Concepts: Repository, Service, ORM preview | In class |
| **2** | 0:50 to 2:00 | **Drill 2, Part A:** Repository and Service | In class (lab) |
| **2** | 2:00 to 3:00 | **Drill 2, Part B:** SQLAlchemy experiment | In class (lab) |
| After class | | **Drill 3:** pattern plan | After class / async |

**Lab PC tips:** you only need Python, a virtual environment and `pip install sqlalchemy` (internet needed once). No Docker or database server is required today.

### Drill 1 (Guided): Strategy, Factory, Observer and a Caching Decorator — *Meeting 1*

**Step 1.** Create a folder, a virtual environment, and the file.

```powershell
mkdir patterns-lab
cd patterns-lab
py -m venv .venv
.venv\Scripts\Activate.ps1
New-Item patterns_demo.py -ItemType File
code .
```

```bash
mkdir patterns-lab && cd patterns-lab
python3 -m venv .venv
source .venv/bin/activate
touch patterns_demo.py
code .
```

**Step 2: Factory.** In `patterns_demo.py`, type the exporters, the `EXPORTERS` dictionary and `get_exporter` from section B2. Then add a test at the bottom:

```python
if __name__ == "__main__":
    data = [{"name": "rice", "price": 52.0, "stock": 20}]
    print(get_exporter("csv")(data), end="")
    print(get_exporter("json")(data))
    try:
        get_exporter("xml")
    except ValueError as error:
        print("Error:", error)
```

Run it:

```powershell
py patterns_demo.py
```

```text
name,price,stock
rice,52.0,20
[{"name": "rice", "price": 52.0, "stock": 20}]
Error: Unknown export format: xml
```

**Step 3: Strategy.** Add the three pricing functions and `total_for` from section B4 (above the `if __name__` block), and add these lines **inside** the block:

```python
    print(total_for(25.0, 12))
    print(total_for(25.0, 12, pricing=senior_discount))
    print(total_for(25.0, 12, pricing=bulk_discount))
```

Expected new output:

```text
300.0
240.0
270.0
```

**Step 4: Observer.** Add the `StockEvents` class and the two subscribers from section B4, then inside the block:

```python
    events.publish("Bottled water", 12)
    events.publish("Canned sardines", 3)
```

Expected new output:

```text
[log] Bottled water now has 12
[log] Canned sardines now has 3
[alert] restock Canned sardines!
```

**Step 5: Caching decorator.** Add the `cached` decorator from section B3 plus this test setup, using a **fake clock** so you do not need to wait 60 seconds:

```python
calls = {"count": 0}
fake_now = [0.0]


@cached(ttl_seconds=60, clock=lambda: fake_now[0])
def slow_lookup(item_id):
    calls["count"] += 1
    return {"id": item_id}
```

Inside the block:

```python
    slow_lookup(1)
    slow_lookup(1)
    print("calls after 2 lookups:", calls["count"])
    fake_now[0] = 61
    slow_lookup(1)
    print("calls after TTL passed:", calls["count"])
```

Expected new output:

```text
calls after 2 lookups: 1
calls after TTL passed: 2
```

**Step 6.** Commit: `git init`, then `git add .`, `git commit -m "Add pattern examples"` (add `.venv/` to `.gitignore` first).

**Checks:** you can explain, for each of the four examples, **which pain** it removes, and why Strategy needed **no class** in Python.

### Drill 2 (Semi-Guided): Repository, Service and a SQLAlchemy Experiment — *Meeting 2*

**Part A: Repository and Service with fakes.** Create `service_demo.py`. Type the `Cache` protocol, `DictCache` and the `InMemoryItemRepository` (sections B3 and B5), then fill in the service:

```python
class OutOfStockError(Exception):
    pass


class ItemService:
    def __init__(self, repo, cache, events=None):
        # TODO: keep the three arguments as private attributes
        ...

    def restock(self, item_id, quantity):
        # TODO: add stock through the repository, then delete the cache key
        #       f"item:{item_id}"
        ...

    def sell(self, item_id, quantity):
        # TODO: 1. get the item; if None, raise LookupError
        #       2. if quantity > item["stock"], raise OutOfStockError
        #          with the message f"only {item['stock']} left"
        #       3. remove stock through the repository and delete the cache key
        #       4. if events is set and the remaining stock is 5 or less,
        #          call events(item["name"], remaining)
        #       5. return price * quantity
        ...
```

Add these checks at the bottom and run the file:

```python
if __name__ == "__main__":
    repo = InMemoryItemRepository(
        [{"id": 1, "name": "Canned sardines", "price": 25.0, "stock": 8}])
    cache = DictCache()
    cache.set("item:1", "stale", 60)
    alerts = []
    service = ItemService(
        repo, cache, events=lambda name, left: alerts.append((name, left)))

    print(service.sell(1, 5))
    print("cache cleared:", cache.get("item:1") is None, "alerts:", alerts)
    try:
        service.sell(1, 10)
    except OutOfStockError as error:
        print("Error:", error)
    assert service.sell(1, 1) == 25.0
    assert repo.get(1)["stock"] == 2
    print("all asserts passed")
```

```text
125.0
cache cleared: True alerts: [('Canned sardines', 3)]
Error: only 3 left
all asserts passed
```

**Check:** you tested business rules with **no MySQL, no Redis and no Flask**. Explain which two ideas from Module 9 made that possible.

**Part B: the SQLAlchemy experiment.**

1. Install: `pip install sqlalchemy`.
2. Create `orm_demo.py` and type the models from section B7 (`Base`, `Category`, `Item`).
3. Add the engine, the seed data and the two queries (low-stock `select` and `session.get`).
4. Add the **query counter** and the two loops (lazy and eager).

Fill in what is missing in this part of the starter:

```python
    # TODO: use select(Item) with .where(...) to print items priced above 18.0,
    #       ordered by price. Which two items do you expect?
    expensive = ...
    print(expensive)
```

Run the file. Expected output (the `expensive` line depends on your query; it should list Bottled water and Canned sardines, ordered by price):

```text
[Item(id=1, name='Bottled water', stock=0), Item(id=3, name='Canned sardines', stock=6)]
Item(id=1, name='Bottled water', stock=10)
N+1 queries: 3
eager queries: 2
```

**Checks:** you can explain why lazy loading ran **3** queries and eager loading **2**; you changed `stock` with `item.stock += 10` and saved it with `commit()` and no SQL; and you can name one advantage and one risk of an ORM.

### Drill 3 (Challenge): Your Pattern Plan — *after class*

**Requirements.** In the design document of your **final project** (`docs/design.md`), add a new section **"Patterns"** with **2 to 3 patterns**, chosen from your **audit report** (Module 9) and your class diagram (Module 10).

**Acceptance criteria:**

- **2 to 3 patterns** (at least **one** application-level pattern such as Repository or Service layer).
- For each pattern, a short entry with: **Pattern name**, **Problem** (linked to a specific finding in your audit, by number), **Where** (the module, class or layer it will live in), **How** (3 to 5 sentences), **Trade-off** (what it costs), and **Alternative considered** (a simpler option, and why you did not pick it).
- An updated **class diagram** (Mermaid) that shows the patterns (for example, `ItemService ..> ItemRepository`, the cache adapter, a strategy function or interface).
- A short **ORM note** (4 to 6 sentences): which of your entities become models, one relationship you will model, where an **N+1** risk could appear in your project, and how you would avoid it.
- No pattern is included "just to have it." You must be able to say what **breaks or hurts** without it.

**Template (copy and fill in):**

~~~markdown
## Patterns

### Pattern 1: Repository
- **Problem:** Audit finding #5: raw SQL strings are scattered across routes.
- **Where:** `app/repositories/item_repository.py`
- **How:** ...
- **Trade-off:** ...
- **Alternative considered:** ...

### Pattern 2: ...

### ORM note
...
~~~

### Graded Deliverable: Pattern Plan

| Item | Details |
|---|---|
| Output | **Pattern plan** added to the design document |
| Contents | A "Patterns" section in `docs/design.md` meeting every acceptance criterion in Drill 3, with an updated class diagram. Your `patterns_demo.py` and `service_demo.py` from the drills in the repository are encouraged as evidence |
| Due | At the start of your **Module 12** meeting (week of Mar 8 to 13), unless your instructor sets a different time |
| Submission | Repository URL (with the file path) on the learning platform. The **Pre-final Exam (Mar 15 to 17)** covers Modules 9 to 12 |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Patterns chosen and justified | 35 | 2 to 3 patterns; each solves a **named, real pain** and is not decorative |
| Link to your audit and design | 20 | Each pattern cites an audit finding; fits your class diagram and architecture |
| Design sketch | 15 | An updated Mermaid class diagram with correct relationships and interfaces |
| Trade-offs and alternatives | 15 | Honest cost of each pattern; a simpler alternative is discussed |
| ORM note | 10 | Relevant entities and relationship; a real N+1 risk and its fix |
| Clarity and Git history | 5 | Easy to read; at least 2 commits |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'sqlalchemy'` | Virtual environment not active, or not installed | Activate `.venv`, then `pip install sqlalchemy` |
| `sqlalchemy.exc.ArgumentError: Mapper ... could not assemble any primary key columns` | Model has no primary key | Add `id: Mapped[int] = mapped_column(primary_key=True)` |
| `sqlalchemy.exc.InvalidRequestError: ... expression 'Item' failed to locate a name` | Relationship refers to a class that is not defined or imported yet | Use the exact class name in quotes (`list["Item"]`) and make sure both classes exist before queries run |
| `DetachedInstanceError` | Using an object after the session closed | Read what you need inside the `with Session(...)` block |
| `TypeError: __init__() got an unexpected keyword argument` | Passing a name that is not a column or relationship | Check the attribute names in the model |
| N+1 counter prints `0` | The listener was registered after the queries ran, or the objects were already loaded | Register `before_cursor_execute` first and call `session.expire_all()` |
| `TypeError: wrapper() got an unexpected keyword argument` in the decorator | The simple `cached` wrapper accepts positional arguments only | Call with positional arguments, or extend the wrapper to handle keyword arguments |
| Service test fails with `KeyError: 'stock'` | The fake repository returns items without every field | Make the fake data match the real columns |
| `NameError: name 'DictCache' is not defined` | You skipped a class when copying | Add the missing class above where it is used |
| You cannot decide which pattern to pick | You started from patterns, not pain | Re-read your audit; choose the **top 3 findings** and ask which pattern removes each |

### Stretch Goal (optional)

Add a **Strategy** for the exporter in your Drill 1 file that **sorts** items before exporting (by name, by price, or by stock). Pass the sorting function into `get_exporter(...)` or into a small `export_items(items, kind, sort_by=...)` function. Write two sentences about how the code would look with `if/elif` instead.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** Your checkout code has a long `if method == "cash": ... elif method == "gcash": ...`. A new payment type must be added every month. Which pattern fits best, and what does the change look like?

- A. Singleton: create one global checkout object
- B. Strategy: each payment type is its own function or class, and new types are added without editing existing code
- C. Observer: make the cashier subscribe to payments
- D. Facade: hide the checkout page from users

**Correct Answer: B**
Strategy makes the changing rule swappable and follows Open/Closed. C is a distractor: Observer is for broadcasting events, not for choosing between algorithms.

---

**Question 2.** What is the main purpose of the **Adapter** in this code?

```python
class RedisCache:
    def __init__(self, client):
        self._client = client

    def get(self, key):
        return self._client.get(key)

    def set(self, key, value, ttl):
        self._client.set(key, value, ex=ttl)
```

- A. To make Redis run faster
- B. To make Redis a singleton
- C. To make the Redis library match the `Cache` interface that **your** code depends on
- D. To store data in MySQL instead of Redis

**Correct Answer: C**
The adapter isolates a third-party API behind your own interface, so the service can use any cache. A is wrong: adapters add a small wrapper and do not improve speed.

---

**Question 3.** In Python, what is usually enough instead of writing a Singleton class?

- A. A module-level object, because Python imports a module only once
- B. A class with a private constructor
- C. A decorator that blocks all other classes
- D. A global variable inside every function

**Correct Answer: A**
Every `import` of the same module shares one object. B describes an approach for other languages.

---

**Question 4.** You loop over 500 categories and print each category's items, and the page takes many seconds. The log shows 501 SQL queries. What is the problem and the fix?

- A. The database is too small; upgrade the server
- B. SQLAlchemy cannot load relationships
- C. The cache TTL is too short
- D. The N+1 problem; use eager loading such as `selectinload(Category.items)`

**Correct Answer: D**
One query for the categories plus one per category is the N+1 pattern. C is tempting because caching also reduces load, but it would not remove the extra queries on the first request.

---

**Question 5.** (Design reasoning) Why can an `ItemService` that receives its `repo` and `cache` as arguments be tested more easily than one that creates `pymysql.connect(...)` and `redis.Redis(...)` inside its methods?

- A. Because Python runs constructors faster
- B. Because in a test you can pass in fakes, so no real database or Redis is needed, which is Dependency Inversion in practice
- C. Because constructor arguments are always validated
- D. Because classes with arguments cannot raise errors

**Correct Answer: B**
Injected collaborators can be replaced. A hard-wired service always needs the real servers, so tests become slow and fragile.

---

**Question 6.** (Short scenario) A teammate wants to use five patterns (Singleton, Factory, Builder, Observer and Facade) in a project of about 300 lines "to show we know design." How do you respond?

**Model Answer:** Patterns are solutions to specific pains, not decoration. Ask for each one: "Which audit finding or real problem does this remove?" If there is none, it adds reading cost without benefit (a YAGNI violation). Choose **2 to 3** patterns tied to named findings, justify them in writing, and note the simpler alternative you considered.

---

**Question 7.** (Short scenario) Your model changes: you add a `supplier_id` column to `items`. In the midterm project you would run `docker compose down -v` and lose all data. What would you do with an ORM, and why is it better?

**Model Answer:** Update the model, then run `flask db migrate` to generate a migration script and `flask db upgrade` to apply it to the existing database. The migration changes the schema while **keeping the data**, and the script is a file in Git, so the change is reviewable, repeatable on other machines, and can be rolled back.

---

**Question 8.** Which statement about a **Repository** is correct?

- A. It stores business rules such as "cannot sell more than the stock"
- B. It hides how data is stored behind methods like `get` and `add_stock`, so SQL lives in one place
- C. It sends notifications when stock changes
- D. It replaces the need for a database

**Correct Answer: B**
That is the Repository's job. A describes the **Service layer**, which is the most common mix-up.
