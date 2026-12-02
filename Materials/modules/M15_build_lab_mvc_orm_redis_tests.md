# Module 15 — Build Lab: MVC + SQLAlchemy + Alembic + Redis + Tests

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 15 of 16 (Final term) |
| Calendar window | The **second meeting of Week 14** (Mar 29 to Apr 3) and **Week 15** (Apr 5 to 10, one meeting; Apr 9 is a holiday) |
| Meetings | About **2 lab meetings** of about 3 hours each. **Most of the work happens async**, so plan about 12 to 15 hours outside class |
| Meeting split | **Lab 1 (Week 14):** factory, models, migration, service, first routes. **Lab 2 (Week 15):** tests, monitoring, Redis features, Docker, progress check. Everything else is **after class / async** |
| Estimated study time | About 6 hours in class + 12 to 15 hours async |
| Tools needed | Python 3.12+, Docker Desktop, Git, VS Code, your skeleton from Module 14 |
| Versions assumed | Flask 3.x, Flask-SQLAlchemy 3.1, SQLAlchemy 2.x, Flask-Migrate 4 (Alembic), `redis` 5+, `pytest`, `fakeredis`. If a command or import differs in your versions, check the current documentation |
| Focus of this module | **The big build.** You refactor from the midterm "one file, raw SQL" structure to **MVC + ORM + service layer + migrations + tests**, using the tracker as the worked example. Then you apply the same steps to **your own project** |

### Learning Objectives

By the end of this module, you will be able to:

1. **Build** a Flask application with an **application factory**, environment-based config, and blueprints.
2. **Model** your data with **SQLAlchemy 2.0** (`Mapped`, `mapped_column`, `select()`) and manage the schema with **Flask-Migrate (Alembic)**.
3. **Apply** the layering rule: controllers call services, services use models and the cache, and models know nothing about Flask routes.
4. **Implement** Redis cache-aside with invalidation and a rate limiter, both of which **fail open** when Redis is down.
5. **Add** a `/health` endpoint, structured request logs and request timing, and **write** `pytest` tests for models, services and routes using a separate test database and `fakeredis`.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Your midterm project, pain points and audit | Modules 8 and 9 |
| Repository, Service layer, Adapter, dependency injection, ORM and N+1 | Module 11 |
| UML class diagram and ERD for the data model | Module 10 |
| Scaling Plan: which concepts you will implement | Modules 12 and 13 |
| ADRs, and the skeleton with `create_app()` | Module 14 |
| Redis cache-aside, TTL, rate limiting | Module 7 |

### What You Will Produce

A **working MVC + ORM application with tests** for your final project: a progress check at the Week 15 meeting. It must run with `docker compose up`, and have migrations, a Redis cache with invalidation, a `/health` endpoint, structured logs and a passing `pytest` suite. (The final defense is in Module 16.)

---

## B. Main Lesson

### B1. The Plan: From Midterm to MVC

Your midterm had routes, SQL, caching and validation mixed in `app.py`. The final structure separates them:

```mermaid
flowchart LR
    U[Browser] --> C[Controller<br/>Flask blueprint]
    C --> S[Service layer<br/>rules and caching]
    S --> M[Models<br/>SQLAlchemy]
    S --> K[Cache adapter<br/>Redis]
    M --> D[(MySQL)]
    K --> R[(Redis)]
    C --> V[View<br/>Jinja templates]
```

**The layering rule (memorize it):**

> **Controllers call services. Services use models and the cache. Models know nothing about Flask routes.**

| Layer | Knows about | Must **not** know about |
|---|---|---|
| **Controller** (blueprint) | Requests, forms, templates, the service | SQL, Redis commands |
| **Service** | Business rules, models, the cache adapter | Flask `request`, templates |
| **Model** | Columns, relationships, small helper methods | Routes, Redis |
| **Cache adapter** | The Redis client | Business rules |

**How the midterm pain points get fixed:**

| Midterm pain point | Where it goes now |
|---|---|
| `get_connection()` repeated in every route | The `db` session (`extensions.py`), created once |
| Raw SQL strings inside routes | **Models** and **service** queries using `select()` |
| `schema.sql` and `down -v` to change the schema | **Models + Alembic migrations** |
| Redis calls and cache keys scattered | `CacheService` (Adapter) plus the service layer |
| Validation, SQL and HTML in one function | Controller parses; **service validates rules**; template renders |
| Magic numbers (`10`, `60`, `100`) | `Config` values |
| No tests | `pytest` with fixtures, a test database and `fakeredis` |
| No visibility | `/health`, JSON logs, request timing |

**The target structure:**

```text
sari-sari-tracker/
├── app/
│   ├── __init__.py          # create_app(), logging, error handlers
│   ├── config.py            # Config, TestConfig, ProdConfig
│   ├── extensions.py        # db, migrate
│   ├── cli.py               # "flask seed" command
│   ├── rate_limit.py        # Redis fixed-window limiter
│   ├── models/
│   │   ├── __init__.py
│   │   └── item.py          # Category, Item
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── items.py         # blueprint: list, add, restock, delete, API
│   │   └── health.py        # blueprint: /health
│   ├── services/
│   │   ├── __init__.py
│   │   ├── cache.py         # CacheService (Redis adapter)
│   │   └── item_service.py  # business rules and cache-aside
│   ├── templates/           # base.html, index.html, form.html, error.html
│   └── static/
├── migrations/              # created by Flask-Migrate; commit these files
├── tests/
│   ├── conftest.py
│   ├── test_models.py
│   ├── test_services.py
│   ├── test_routes.py
│   └── test_rate_limit.py
├── docs/                    # UML, ERD, ADRs, scaling plan
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

### B2. Application Factory and Configuration

An **application factory** is a function, `create_app()`, that **builds** the Flask app from a **config class**. It lets tests create an isolated app with a test config, and lets Docker create one with production settings.

**Config from the environment:** classes group settings, and **secrets and connection strings come from environment variables**, never from code.

| Class | Used for |
|---|---|
| `Config` | Defaults and environment variables |
| `TestConfig` | In-memory SQLite and no real Redis, so tests are fast and safe |
| `ProdConfig` | Production: debug off |

**Extensions** (`db`, `migrate`) are created in `extensions.py` **without** an app, then attached in `create_app` with `init_app`. That avoids circular imports.

**Common mistakes:**

- Creating `db = SQLAlchemy(app)` at import time. It ties your models to one app instance.
- Reading `os.environ` all over the code. Read it **once**, in `config.py`.

### B3. Models and Migrations

A **model** is a Python class mapped to a table. This is SQLAlchemy 2.0 style, with type-annotated columns. Notice that the model has **no Flask routes and no Redis**.

**Migrations (Alembic through Flask-Migrate).** A migration is a version-controlled script that changes the schema. The workflow:

| Command | What it does | When |
|---|---|---|
| `flask --app app db init` | Creates the `migrations/` folder | Once |
| `flask --app app db migrate -m "message"` | **Compares models with the database** and writes a migration script | After you change a model |
| *(open and read the script)* | Check what it will do | Every time |
| `flask --app app db upgrade` | Applies pending migrations | After `migrate`, and when deploying |
| `flask --app app db downgrade` | Undoes the last migration | If something is wrong |

**Commit the files in `migrations/`.** They are part of your source code. A teammate who clones the repo runs `db upgrade` and gets the same schema.

**Common mistakes:**

- Running `migrate` and `upgrade` without reading the generated script. Autogenerate can miss renames (it sees a drop plus an add).
- Editing an already-applied migration. Create a new one instead.
- Forgetting that `TestConfig` uses `db.create_all()` (fast, no migrations), while the real database uses migrations.

### B4. Service Layer and the Cache Adapter

The **service** holds the business rules and the cache-aside logic. The **cache adapter** (`CacheService`) wraps Redis so the service never writes Redis commands. Both fail **open**: if Redis is down, the app works (slower).

Key rules in the worked example:

- Keys are namespaced (`item:42`), TTL comes from config, and `CacheService.item_key()` is the **only** place that builds the key (DRY).
- `restock` and `delete_item` **invalidate** the cache after the database commit.
- The service raises `ValidationError` (with a list of messages) and `LookupError`, and **never** touches Flask.

### B5. Controllers, Validation and Error Handling

A **blueprint** groups related routes. In the example, `items.py` has the item routes and `health.py` has `/health`.

**Validation rules:**

- The **controller** converts raw form text (`"12"`) to the right types and rejects what cannot be parsed.
- The **service** enforces business rules (non-negative price, existing category).
- Routes return a **400** with friendly messages on bad input, a **404** for a missing item, and a redirect after a successful POST.

**Error handlers** turn failures into friendly pages: **404**, **429** (too many requests) and **500**. Users **never** see a stack trace; the real error goes to the logs. On a 500, the handler also **rolls back** the database session.

> **Warning:** never run a public app with `debug=True`. The Flask debugger can run code, and it shows source code in the browser.

### B6. Monitoring Basics

Three things you will implement:

| Feature | What it does | Where |
|---|---|---|
| **`/health`** | Checks the database and Redis; returns `ok`, `degraded` (Redis down) or `error` (database down, HTTP 503) | `controllers/health.py` |
| **Structured logging** | One JSON line per request: method, path, status, duration | `register_logging` in `__init__.py` |
| **Request timing** | `duration_ms` measured from `before_request` to `after_request` | same |

A health endpoint is what a load balancer, Docker health check or uptime tool calls. **Degraded** means "still serving, but something is wrong."

### B7. Testing with pytest

**`pytest`** finds functions named `test_*` and reports failures. Flask's **test client** makes requests **without** starting a server.

| Concept | Meaning |
|---|---|
| **Fixture** | A function that prepares something for tests (`app`, `client`) |
| **Separate test database** | `TestConfig` uses in-memory SQLite, so tests never touch your real data |
| **`fakeredis`** | An in-memory fake Redis, so cache tests need no Redis server |
| **Arrange, Act, Assert** | Set up data, run the code, check the result |
| `@pytest.mark.parametrize` | Run the same test with several inputs |

**What to test (test pyramid):**

| Level | Count | Examples |
|---|---|---|
| **Models** | few | `is_low()` |
| **Services** (most tests) | many | validation rules, cache hit/miss, invalidation, restock |
| **Routes** (a few) | some | list returns 200, bad input returns 400, 404, `/health` |

Because the service receives its collaborators, you can test business rules **without** a browser, MySQL or Redis. This is the payoff of Modules 9 and 11.

### B8. Code Quality

- **`ruff`** (or `flake8`) finds style problems and some bugs; **`black`** formats code automatically.
- Keep functions **short** and named for what they do.
- Run the linter and the tests **before every push**.

```powershell
ruff check .
python -m pytest -q
```

### B9. Eight System Design Concepts Thread

This module is where the **three required concepts are implemented**:

| Concept | What you build | Level |
|---|---|---|
| **Caching** | `CacheService`, cache-aside in `ItemService`, TTL and invalidation | **Implement** |
| **Monitoring** | `/health`, JSON logs, request timing | **Implement** |
| **Rate limiting** | Redis fixed-window limiter (Drill 2) | **Implement** (or choose async) |
| **Async processing** | Background job with RQ (optional) | Stretch |
| Load balancing, replication, sharding, CDN, CAP | Remain **analysis** in your Scaling Plan | Analyze |

---

## C. Analogies and Use Cases

### Analogies

**1. The layered app is a sari-sari store with clear stations.**
The **counter** (controller) greets the customer and takes the order. The **tindera's rules** (service) decide: "Do we have enough? Is the price right?" The **storeroom and the listahan** (models and database) hold the actual goods and records, and the **display shelf** (Redis cache) holds the popular items for speed. The counter never walks into the storeroom, and the storeroom never talks to customers.
*Design lesson: each station has one job, and requests flow through them in order.*

**2. A migration is a renovation permit with a rollback plan.**
You do not knock down walls without a plan on paper. A migration describes exactly what changes, can be reviewed, and (with `downgrade`) can be undone. Anyone who rebuilds the house later follows the same steps in order.
*Design lesson: change structure through reviewed, repeatable steps, not by hand.*

**3. Tests are the pre-opening checklist of the store.**
Before opening, the owner checks: lights on, change in the cash box, shelves stocked, fridge cold. Doing it manually every morning is slow and unreliable, so you write the checklist once and run it every time you change something.
*Design lesson: automated checks let you change code with confidence.*

### Use Cases

**1. Online store release.** A developer changes how discounts are calculated. The service tests (one for each discount rule) fail immediately in a few seconds, before anyone has deployed, and the bug is fixed in minutes instead of reaching customers.
*Design lesson: fast, focused tests catch regressions where they are cheap.*

**2. School portal schema change.** Adding a "section" column to students is done with a migration. It is reviewed, applied on a copy of the data first, then on the real database, with no data lost. A teammate's machine gets the same change with one command.
*Design lesson: migrations make schema changes safe and repeatable.*

**3. Ride-hailing health checks.** When the database slows down, `/health` starts returning `degraded`. The monitoring tool alerts the team before riders notice, and the logs show which requests are slow.
*Design lesson: you cannot respond to what you cannot see.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- Use the layering rule: **controllers call services; services use models and the cache; models know nothing about Flask.**
- The **application factory** builds the app from a **config** (secrets from the environment), which makes testing and Docker easy.
- **Models** (SQLAlchemy 2.0) describe tables; **migrations** (Alembic) evolve the schema, and the migration files are committed.
- The **cache adapter** and **service** implement cache-aside, TTL and invalidation, and fail **open** when Redis is down.
- Validate at the **controller** (parse input) and the **service** (business rules); show friendly errors and never stack traces.
- **Monitoring basics:** `/health` (ok, degraded, error), JSON request logs, request timing.
- **Test services most**, models a little, routes a few; use a separate test database and `fakeredis`.
- Run `ruff` and `pytest` before every push.

### FAQs

**1. Why does the service take `session` and `cache` as arguments instead of importing them?**
So you can pass **different ones in tests** (an in-memory database and a fake Redis). It is dependency injection from Module 9, and it is the reason the tests run in milliseconds.

**2. My `flask db migrate` says "No changes detected." Why?**
The models were not imported when Alembic looked, so it saw no tables. Make sure `app/models/__init__.py` imports every model, and that `create_app` (or the blueprints) import `app.models`. Also check that `db upgrade` has not already applied the same schema.

**3. Tests pass on my laptop but fail in Docker or on a classmate's machine. Why?**
Usually a hidden dependency: an environment variable, a database file, or a Redis server that tests accidentally use. Tests should use `TestConfig` (in-memory SQLite and `fakeredis`) and never read real settings.

**4. I get `RuntimeError: Working outside of application context`.**
Code that uses `db.session` or `current_app` ran outside a Flask app context. In tests, use the `app` fixture (it pushes the context). In scripts or the shell, use `with app.app_context():`.

**5. How many tests do I need?**
At least **8**, including **at least 2 service tests**, **1 cache test** (hit, miss and invalidation) and **3 route tests**. More is better. A test that fails when you break the code is worth ten that always pass.

**Next up:** In **Module 16** you will deploy from a fresh clone with `docker compose up`, expose only the app port through a tunnel, check security, and defend your design.

---

## E. Guided Drills / Code Projects

> **Time realism:** this module has about **two lab meetings**. The worked example below is **complete**, so you can type it in **Lab 1 and Lab 2** and spend your async time **applying it to your own project** (Drill 3). Mark each step as *in class* or *async* in your own plan.

### Lab Session Plan

| Meeting | Time | Activity | Where |
|---|---|---|---|
| **Lab 1 (Week 14, second meeting)** | 0:00 to 0:30 | Layering rule, factory, migrations (review) | In class |
| **Lab 1** | 0:30 to 3:00 | **Drill 1, steps 1 to 7:** config, models, migration, cache, service, controllers, factory | In class (lab) |
| **Async** | | Finish Drill 1 (steps 8 to 10); start your own models | After class / async |
| **Lab 2 (Week 15)** | 0:00 to 1:30 | **Drill 2:** tests and rate limiter | In class (lab) |
| **Lab 2** | 1:30 to 2:30 | Docker run, `/health`, progress check | In class (lab) |
| **Lab 2** | 2:30 to 3:00 | Questions; plan the remaining work | In class |
| Async until the defense | | **Drill 3:** apply it to your own project | After class / async |

**Lab PC tips:** `pip install` needs internet; Docker image downloads need time and disk space; commit often and **push** so your work is safe if a lab PC resets. Never store real passwords on a shared PC.

### Drill 1 (Guided): The Worked Refactor (Tracker Example)

You will build the tracker in the target structure. Everything below was run and tested. **Type the code** rather than pasting it, and read each file as you go.

**Step 1: start from your skeleton (Module 14).** Activate the virtual environment, then confirm that the tests pass.

```powershell
cd sari-sari-tracker
.venv\Scripts\Activate.ps1
python -m pytest -q
```

Add the dependencies, if missing, to `requirements.txt` (`Flask`, `Flask-SQLAlchemy`, `Flask-Migrate`, `PyMySQL`, `redis`, `gunicorn`, `pytest`, `fakeredis`, and optionally `ruff`).

**Step 2: configuration.** Replace `app/config.py`:

```python
import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///dev.db")
    REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    CACHE_TTL_SECONDS = int(os.environ.get("CACHE_TTL_SECONDS", "60"))
    LOW_STOCK_LIMIT = 10
    RATE_LIMIT = int(os.environ.get("RATE_LIMIT", "100"))
    RATE_WINDOW_SECONDS = 60


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    REDIS_URL = None          # tests plug in fakeredis instead


class ProdConfig(Config):
    DEBUG = False
```

**Step 3: models.** Create `app/models/item.py`:

```python
from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..extensions import db


class Category(db.Model):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)
    items: Mapped[list["Item"]] = relationship(back_populates="category")


class Item(db.Model):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    price: Mapped[Decimal] = mapped_column(Numeric(8, 2))
    stock: Mapped[int] = mapped_column(default=0)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    category: Mapped["Category"] = relationship(back_populates="items")

    def is_low(self, limit=10):
        return self.stock <= limit

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": str(self.price),
            "stock": self.stock,
            "category": self.category.name,
        }
```

and `app/models/__init__.py`:

```python
from .item import Category, Item

__all__ = ["Category", "Item"]
```

**Step 4: the first migration.** First, make sure Alembic can **see** your models. Add this line inside `create_app` in `app/__init__.py`, right after `migrate.init_app(app, db)`:

```python
    from . import models  # noqa: F401  (registers the models for migrations)
```

Without it, `flask db migrate` reports `No changes in schema detected`, because nothing imported the models. (The full `app/__init__.py` in Step 8 already contains this line.) Now run these from the project root (the dev database is a local SQLite file, because `DATABASE_URL` is not set):

```powershell
flask --app app db init
flask --app app db migrate -m "create categories and items"
flask --app app db upgrade
```

```text
Generating .../migrations/env.py ...  done
Generating .../migrations/alembic.ini ...  done
INFO  [alembic.autogenerate.compare.tables] Detected added table 'categories'
INFO  [alembic.autogenerate.compare.tables] Detected added table 'items'
Generating .../migrations/versions/ea9f15ad1e75_create_categories_and_items.py ...  done
INFO  [alembic.runtime.migration] Running upgrade  -> ea9f15ad1e75, create categories and items
```

(The migration ID will differ, and Alembic prints a few more `INFO` lines. **Open the generated file in `migrations/versions/` and read it**: it should create the two tables.) Commit `migrations/`.

**Step 5: the cache adapter.** Create `app/services/cache.py`:

```python
import json

import redis


class CacheService:
    """Adapter over a Redis client. Redis trouble never breaks the app."""

    def __init__(self, client, default_ttl=60):
        self._client = client
        self._default_ttl = default_ttl

    @staticmethod
    def item_key(item_id):
        return f"item:{item_id}"

    def get_json(self, key):
        if self._client is None:
            return None
        try:
            raw = self._client.get(key)
        except redis.RedisError:
            return None
        return json.loads(raw) if raw else None

    def set_json(self, key, value, ttl=None):
        if self._client is None:
            return
        try:
            self._client.set(key, json.dumps(value), ex=ttl or self._default_ttl)
        except redis.RedisError:
            pass

    def delete(self, key):
        if self._client is None:
            return
        try:
            self._client.delete(key)
        except redis.RedisError:
            pass

    def hit(self, key, window_seconds):
        """Count one hit in a fixed window. Return the count, or None if Redis is down."""
        if self._client is None:
            return None
        try:
            count = self._client.incr(key)
            self._client.expire(key, window_seconds, nx=True)
            return count
        except redis.RedisError:
            return None

    def ping(self):
        if self._client is None:
            return False
        try:
            return bool(self._client.ping())
        except redis.RedisError:
            return False
```

**Step 6: the service layer.** Create `app/services/item_service.py`:

```python
from decimal import Decimal, InvalidOperation

from sqlalchemy import select

from ..models import Category, Item


class ValidationError(Exception):
    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = errors


class ItemService:
    """Business rules and caching. Knows nothing about Flask routes."""

    def __init__(self, session, cache, low_stock_limit=10):
        self._session = session
        self._cache = cache
        self._low_stock_limit = low_stock_limit

    def list_items(self, search=""):
        query = select(Item).order_by(Item.name)
        if search:
            query = query.where(Item.name.like(f"%{search}%"))
        return self._session.scalars(query).all()

    def categories(self):
        return self._session.scalars(select(Category).order_by(Category.name)).all()

    def get_item(self, item_id):
        """Cache-aside lookup. Return (item_dict_or_None, "HIT" or "MISS")."""
        key = self._cache.item_key(item_id)
        cached = self._cache.get_json(key)
        if cached is not None:
            return cached, "HIT"
        item = self._session.get(Item, item_id)
        if item is None:
            return None, "MISS"
        data = item.to_dict()
        self._cache.set_json(key, data)
        return data, "MISS"

    def create_item(self, name, price, stock, category_id):
        errors = []
        name = (name or "").strip()
        if not name:
            errors.append("Name is required.")
        try:
            price = Decimal(str(price))
            if price < 0:
                errors.append("Price cannot be negative.")
        except InvalidOperation:
            errors.append("Price must be a number.")
        if not isinstance(stock, int) or stock < 0:
            errors.append("Stock must be a whole number, zero or more.")
        if self._session.get(Category, category_id) is None:
            errors.append("Category does not exist.")
        if errors:
            raise ValidationError(errors)
        item = Item(name=name, price=price, stock=stock, category_id=category_id)
        self._session.add(item)
        self._session.commit()
        return item

    def restock(self, item_id, quantity):
        if quantity <= 0:
            raise ValidationError(["Quantity must be positive."])
        item = self._session.get(Item, item_id)
        if item is None:
            raise LookupError(f"item {item_id} not found")
        item.stock += quantity
        self._session.commit()
        self._cache.delete(self._cache.item_key(item_id))
        return item

    def delete_item(self, item_id):
        item = self._session.get(Item, item_id)
        if item is None:
            raise LookupError(f"item {item_id} not found")
        self._session.delete(item)
        self._session.commit()
        self._cache.delete(self._cache.item_key(item_id))
```

**Step 7: controllers.** Create `app/controllers/items.py`:

```python
from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

from ..extensions import db
from ..services.item_service import ItemService, ValidationError

bp = Blueprint("items", __name__)


def get_service():
    return ItemService(
        db.session,
        current_app.extensions["cache"],
        current_app.config["LOW_STOCK_LIMIT"],
    )


@bp.route("/")
def index():
    search = request.args.get("q", "").strip()
    service = get_service()
    return render_template(
        "index.html",
        items=service.list_items(search),
        search=search,
        low_limit=current_app.config["LOW_STOCK_LIMIT"],
    )


@bp.route("/items/add", methods=["GET", "POST"])
def add_item():
    service = get_service()
    if request.method == "POST":
        try:
            stock = int(request.form.get("stock", ""))
        except ValueError:
            stock = None
        try:
            service.create_item(
                request.form.get("name"),
                request.form.get("price", ""),
                stock,
                request.form.get("category_id", type=int),
            )
        except ValidationError as error:
            for message in error.errors:
                flash(message, "error")
            return render_template("form.html", item=request.form,
                                   categories=service.categories()), 400
        flash("Item added.", "ok")
        return redirect(url_for("items.index"))
    return render_template("form.html", item={}, categories=service.categories())


@bp.route("/items/<int:item_id>/restock", methods=["POST"])
def restock(item_id):
    try:
        quantity = int(request.form.get("quantity", ""))
        get_service().restock(item_id, quantity)
    except ValueError:
        flash("Quantity must be a whole number.", "error")
    except ValidationError as error:
        flash(error.errors[0], "error")
    except LookupError:
        abort(404)
    else:
        flash("Restocked.", "ok")
    return redirect(url_for("items.index"))


@bp.route("/items/<int:item_id>/delete", methods=["POST"])
def delete_item(item_id):
    try:
        get_service().delete_item(item_id)
    except LookupError:
        abort(404)
    flash("Item deleted.", "ok")
    return redirect(url_for("items.index"))


@bp.route("/api/items/<int:item_id>")
def api_item(item_id):
    data, source = get_service().get_item(item_id)
    if data is None:
        abort(404)
    response = jsonify(data)
    response.headers["X-Cache"] = source
    return response
```

and `app/controllers/health.py`:

```python
from flask import Blueprint, current_app, jsonify
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from ..extensions import db

bp = Blueprint("health", __name__)


@bp.route("/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
        db_status = "up"
    except SQLAlchemyError:
        db_status = "down"
    redis_status = "up" if current_app.extensions["cache"].ping() else "down"
    if db_status == "down":
        status, code = "error", 503
    elif redis_status == "down":
        status, code = "degraded", 200
    else:
        status, code = "ok", 200
    return jsonify(status=status, db=db_status, redis=redis_status), code
```

**Step 8: the factory with logging and error handlers.** The new `app/__init__.py` also registers a `seed` command and the rate limiter, so create **`app/cli.py`** and **`app/rate_limit.py`** first, so the imports work:

`app/cli.py`:

```python
import click
from sqlalchemy import select

from .extensions import db
from .models import Category, Item


def register_cli(app):
    @app.cli.command("seed")
    def seed():
        """Insert sample data if the tables are empty."""
        if db.session.scalar(select(Category)) is not None:
            click.echo("Already seeded.")
            return
        names = ["Canned goods", "Drinks", "Snacks", "Noodles"]
        cats = {name: Category(name=name) for name in names}
        db.session.add_all(cats.values())
        db.session.add_all([
            Item(name="Canned sardines", price=25, stock=6, category=cats["Canned goods"]),
            Item(name="Bottled water", price=20, stock=0, category=cats["Drinks"]),
            Item(name="Instant noodles", price=14.5, stock=24, category=cats["Noodles"]),
            Item(name="Potato chips", price=18, stock=15, category=cats["Snacks"]),
        ])
        db.session.commit()
        click.echo("Seeded 4 categories and 4 items.")
```

`app/rate_limit.py`:

```python
from flask import abort, current_app, request


def register_rate_limit(app):
    @app.before_request
    def rate_limit():
        """Fixed-window limit per client IP. Fails open if Redis is down."""
        if request.endpoint in (None, "static", "health.health"):
            return
        count = current_app.extensions["cache"].hit(
            f"rate:{request.remote_addr}",
            current_app.config["RATE_WINDOW_SECONDS"],
        )
        if count is not None and count > current_app.config["RATE_LIMIT"]:
            abort(429)
```

`app/__init__.py`:

```python
import json
import logging
import time

import redis
from flask import Flask, g, render_template, request

from .config import Config
from .extensions import db, migrate
from .services.cache import CacheService

logger = logging.getLogger("sari_sari")


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    client = None
    if app.config.get("REDIS_URL"):
        client = redis.Redis.from_url(app.config["REDIS_URL"], decode_responses=True)
    app.extensions["cache"] = CacheService(client, app.config["CACHE_TTL_SECONDS"])

    from . import models  # noqa: F401  (registers the models for migrations)
    from .controllers.health import bp as health_bp
    from .controllers.items import bp as items_bp
    app.register_blueprint(items_bp)
    app.register_blueprint(health_bp)

    from .cli import register_cli
    register_cli(app)

    from .rate_limit import register_rate_limit
    register_rate_limit(app)

    register_logging(app)
    register_error_handlers(app)
    return app


def register_logging(app):
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    @app.before_request
    def start_timer():
        g.start = time.perf_counter()

    @app.after_request
    def log_request(response):
        duration_ms = round((time.perf_counter() - g.start) * 1000, 1)
        logger.info(json.dumps({
            "method": request.method,
            "path": request.path,
            "status": response.status_code,
            "duration_ms": duration_ms,
        }))
        return response


def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(error):
        return render_template("error.html", message="Page not found."), 404

    @app.errorhandler(429)
    def too_many_requests(error):
        return render_template("error.html", message="Too many requests. Please slow down."), 429

    @app.errorhandler(500)
    def server_error(error):
        db.session.rollback()
        return render_template("error.html", message="Something went wrong."), 500
```

**Step 9: templates.** Create `base.html`, `error.html`, `index.html` and `form.html` in `app/templates/`. (Note that the links use the blueprint-prefixed names such as `items.index`.)

`app/templates/base.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{% block title %}Sari-Sari Inventory{% endblock %}</title>
  <style>
    body { font-family: sans-serif; max-width: 720px; margin: 2rem auto; }
    table { border-collapse: collapse; width: 100%; }
    th, td { border-bottom: 1px solid #ccc; padding: 0.4rem; text-align: left; }
    .ok { color: green; }
    .error { color: crimson; }
    .low { background: #fff3cd; }
  </style>
</head>
<body>
  <h1><a href="{{ url_for('items.index') }}">Sari-Sari Inventory</a></h1>
  {% with messages = get_flashed_messages(with_categories=true) %}
    {% for category, message in messages %}
      <p class="{{ category }}">{{ message }}</p>
    {% endfor %}
  {% endwith %}
  {% block content %}{% endblock %}
</body>
</html>
```

`app/templates/error.html`:

```html
{% extends "base.html" %}
{% block content %}
<h2>{{ message }}</h2>
<p><a href="{{ url_for('items.index') }}">Back to the item list</a></p>
{% endblock %}
```

`app/templates/index.html`:

```html
{% extends "base.html" %}
{% block content %}
<form method="get">
  <input name="q" value="{{ search }}" placeholder="Search by name">
  <button type="submit">Search</button>
  <a href="{{ url_for('items.add_item') }}">+ Add item</a>
</form>
<table>
  <tr><th>Name</th><th>Category</th><th>Price</th><th>Stock</th><th></th></tr>
  {% for item in items %}
  <tr class="{{ 'low' if item.is_low(low_limit) }}">
    <td>{{ item.name }}</td>
    <td>{{ item.category.name }}</td>
    <td>PHP {{ "%.2f"|format(item.price) }}</td>
    <td>{{ item.stock }}</td>
    <td>
      <form method="post" action="{{ url_for('items.restock', item_id=item.id) }}" style="display:inline">
        <input name="quantity" size="3" value="10">
        <button type="submit">Restock</button>
      </form>
      <form method="post" action="{{ url_for('items.delete_item', item_id=item.id) }}"
            style="display:inline" onsubmit="return confirm('Delete this item?');">
        <button type="submit">Delete</button>
      </form>
    </td>
  </tr>
  {% else %}
  <tr><td colspan="5">No items found.</td></tr>
  {% endfor %}
</table>
{% endblock %}
```

`app/templates/form.html`:

```html
{% extends "base.html" %}
{% block content %}
<h2>Add item</h2>
<form method="post">
  <p><label>Name <input name="name" value="{{ item.get('name', '') }}"></label></p>
  <p><label>Price <input name="price" value="{{ item.get('price', '') }}"></label></p>
  <p><label>Stock <input name="stock" value="{{ item.get('stock', '') }}"></label></p>
  <p><label>Category
    <select name="category_id">
      {% for c in categories %}
      <option value="{{ c.id }}" {{ 'selected' if c.id|string == item.get('category_id', '')|string }}>{{ c.name }}</option>
      {% endfor %}
    </select></label></p>
  <button type="submit">Save</button>
  <a href="{{ url_for('items.index') }}">Cancel</a>
</form>
{% endblock %}
```

**Step 10: run it.** Start Redis (for example, `docker run --rm -p 6379:6379 redis:7` in another terminal), seed and run:

```powershell
flask --app app seed
flask --app app run --debug
```

```text
Seeded 4 categories and 4 items.
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

Open `http://127.0.0.1:5000`. You should see the four items; add, restock, search and delete all work. Then check the API and the logs:

```powershell
curl.exe -i http://127.0.0.1:5000/api/items/1
curl.exe http://127.0.0.1:5000/health
```

```text
X-Cache: MISS
{"category":"Canned goods","id":1,"name":"Canned sardines","price":"25.00","stock":6}
{"db":"up","redis":"up","status":"ok"}
```

The second call to `/api/items/1` returns `X-Cache: HIT`. In the terminal running Flask you should see one JSON log line per request:

```text
{"method": "GET", "path": "/api/items/1", "status": 200, "duration_ms": 0.2}
```

Now **stop Redis** and refresh. **Expected:** the pages still work, and `/health` returns `{"db":"up","redis":"down","status":"degraded"}`. That is **failing open** in action.

**Checks:** the layering rule holds (search your `controllers/` for `select(` and `redis`; you should find none); `migrations/` is committed; `.env` is not.

### Drill 2 (Semi-Guided): Tests, Rate Limiting and Docker

**Part A: fixtures.** Create `tests/conftest.py`:

```python
import fakeredis
import pytest

from app import create_app
from app.config import TestConfig
from app.extensions import db
from app.models import Category, Item
from app.services.cache import CacheService


@pytest.fixture
def app():
    app = create_app(TestConfig)
    app.extensions["cache"] = CacheService(fakeredis.FakeRedis(decode_responses=True))
    with app.app_context():
        db.create_all()
        drinks = Category(name="Drinks")
        db.session.add_all([
            drinks,
            Item(name="Bottled water", price=20, stock=0, category=drinks),
            Item(name="Iced tea", price=15, stock=30, category=drinks),
        ])
        db.session.commit()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()
```

**Part B: tests.** Create these test files. The **service tests** are the most valuable:

`tests/test_services.py`:

```python
import pytest

from app.extensions import db
from app.models import Item
from app.services.item_service import ItemService, ValidationError


def make_service(app):
    return ItemService(db.session, app.extensions["cache"], low_stock_limit=10)


def test_get_item_miss_then_hit(app):
    service = make_service(app)
    first, source1 = service.get_item(1)
    second, source2 = service.get_item(1)
    assert (source1, source2) == ("MISS", "HIT")
    assert first == second and first["name"] == "Bottled water"


def test_restock_updates_stock_and_clears_cache(app):
    service = make_service(app)
    service.get_item(1)                       # fills the cache
    service.restock(1, 10)
    assert db.session.get(Item, 1).stock == 10
    _, source = service.get_item(1)
    assert source == "MISS"                   # cache was invalidated


def test_restock_rejects_non_positive(app):
    with pytest.raises(ValidationError):
        make_service(app).restock(1, 0)


@pytest.mark.parametrize("name, price, stock", [
    ("", "5", 1), ("Rice", "abc", 1), ("Rice", "-1", 1), ("Rice", "5", -2),
])
def test_create_item_validation(app, name, price, stock):
    with pytest.raises(ValidationError):
        make_service(app).create_item(name, price, stock, 1)


def test_create_item_ok(app):
    item = make_service(app).create_item("Coffee sachet", "8.00", 50, 1)
    assert item.id is not None and item.stock == 50
```

`tests/test_models.py`:

```python
from app.extensions import db
from app.models import Item


def test_is_low(app):
    water = db.session.get(Item, 1)
    tea = db.session.get(Item, 2)
    assert water.is_low(10) is True
    assert tea.is_low(10) is False
```

`tests/test_routes.py`:

```python
def test_index_lists_items(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Bottled water" in response.data


def test_search_filters(client):
    response = client.get("/?q=tea")
    assert b"Iced tea" in response.data and b"Bottled water" not in response.data


def test_add_item_redirects(client):
    response = client.post("/items/add", data={
        "name": "Coffee sachet", "price": "8", "stock": "50", "category_id": "1"})
    assert response.status_code == 302


def test_add_item_invalid_shows_errors(client):
    response = client.post("/items/add", data={
        "name": "", "price": "x", "stock": "1", "category_id": "1"})
    assert response.status_code == 400 and b"Name is required." in response.data


def test_api_item_cache_header(client):
    assert client.get("/api/items/1").headers["X-Cache"] == "MISS"
    assert client.get("/api/items/1").headers["X-Cache"] == "HIT"


def test_unknown_item_404(client):
    assert client.get("/api/items/999").status_code == 404


def test_health_ok(client):
    body = client.get("/health").get_json()
    assert body == {"status": "ok", "db": "up", "redis": "up"}
```

`tests/test_rate_limit.py`:

```python
def test_rate_limit_returns_429(app, client):
    app.config["RATE_LIMIT"] = 3
    codes = [client.get("/").status_code for _ in range(5)]
    assert codes == [200, 200, 200, 429, 429]


def test_health_is_not_rate_limited(app, client):
    app.config["RATE_LIMIT"] = 1
    codes = [client.get("/health").status_code for _ in range(4)]
    assert codes == [200, 200, 200, 200]
```

Run them:

```powershell
python -m pytest -q
```

```text
..................                                                       [100%]
18 passed in 0.25s
```

(The timing will differ.) Now **break something on purpose**: in `ItemService.restock`, delete the line that clears the cache, and run the tests again. **Which test fails, and what does its message say?** Restore the line. This is how tests protect you.

**Part C: write your own tests.** Add at least **three** more tests, using the examples as models. Suggestions:

1. A service test that `delete_item` removes the item and clears its cache key.
2. A route test that a restock with quantity `abc` shows an error message and does not change the stock.
3. A test that when the cache is `None` (no Redis), `get_item` still returns the item with source `"MISS"` (hint: build the service with `CacheService(None)`).

**Part D: the rate limiter.** It is already registered. Read `app/rate_limit.py`, then run only its tests, and explain in two sentences why `/health` is excluded (a monitoring tool should not be rate limited, and its calls should not count against users).

**Part E: Docker.** Add this to `docker-compose.yml` (the `web` service from Module 14), so migrations run on start:

```yaml
    environment:
      DATABASE_URL: mysql+pymysql://${DB_USER}:${DB_PASSWORD}@db:3306/${DB_NAME}
      REDIS_URL: redis://redis:6379/0
      SECRET_KEY: ${SECRET_KEY}
      RATE_LIMIT: ${RATE_LIMIT:-100}
    command: >
      sh -c "flask --app app db upgrade &&
             gunicorn -b 0.0.0.0:5000 'app:create_app()'"
```

Add `RATE_LIMIT=100` to `.env.example`. Then:

```powershell
docker compose up --build
docker compose exec web flask --app app seed
```

Open `http://localhost:5000` and `http://localhost:5000/health` (expected: `{"db":"up","redis":"up","status":"ok"}`).

> **Notes:** the `db upgrade` runs every time the container starts, which is safe because it only applies **pending** migrations. If you scale to several web copies, run the upgrade once separately instead of in every copy. Remember to **commit the `migrations/` folder**: if it is missing from the image, `db upgrade` will do nothing.

**Checks:** all tests pass; the app works in Docker; `/health` is `ok`; with `docker compose stop redis`, `/health` becomes `degraded` and the pages still load.

### Drill 3 (Challenge): Build Your Own Project the Same Way

**Requirements.** Apply the structure and layering to **your own final project** (your MVP from Module 13). The worked example is your template, not something to copy line for line.

**Acceptance criteria (the progress check, Week 15):**

- **Structure:** the target folder tree from section B1; an `app/__init__.py` with `create_app(config_class)`; config from environment variables; `extensions.py`.
- **Layering:** controllers contain **no SQL and no Redis calls**; services contain **no Flask `request`**; models contain **no routes**.
- **Models and migrations:** at least **3 models** with a relationship; migrations in Git (`migrations/versions/` has at least one script); the app starts on an empty database after `flask db upgrade`.
- **Features:** your **MVP list** from Module 13 (at least 4 working features, including CRUD for the main entity).
- **Redis:** cache-aside for at least one read with a **TTL** and **invalidation**; **either** a rate limiter **or** an async job (RQ) as your third implemented concept; the app still works if Redis is down.
- **Validation and errors:** invalid input shows a clear message (HTTP 400); 404 and 500 pages do not show stack traces.
- **Monitoring:** `/health` (ok, degraded, error), JSON request logs with timing.
- **Tests:** at least **8 tests** that pass: **2 service tests**, **1 cache test** (miss, hit and invalidation), **3 route tests**, and any 2 more. They use `TestConfig` and `fakeredis`.
- **Quality:** `ruff check .` shows no errors; functions are short.
- **Docker:** `docker compose up --build` works from a **fresh clone** after copying `.env.example` to `.env`.
- **Git:** at least **15 commits** with clear messages, no secrets, and a README that explains setup, tests and structure.

**Suggested order of work (a plan to follow):**

| Order | Task | Done when |
|---|---|---|
| 1 | Models and the first migration | `flask db upgrade` creates your tables |
| 2 | One service method with a service test | The test passes |
| 3 | One controller route and template | The page works in the browser |
| 4 | Cache-aside plus invalidation with a cache test | HIT, MISS and invalidation tested |
| 5 | Remaining features, one at a time (service, test, controller, template) | Each has at least one test |
| 6 | `/health`, logs, error handlers | Redis stop shows `degraded` |
| 7 | Third concept (rate limiter or async) | Behavior shown and tested |
| 8 | Docker from a fresh clone | Fresh-clone test passes |

### Graded Deliverable: Working MVC + ORM App with Tests (Progress Check)

| Item | Details |
|---|---|
| Output | **Working MVC + ORM app with tests** (progress check) |
| Contents | Your GitHub repository meeting every acceptance criterion in Drill 3 |
| Due | **Progress check at the Week 15 meeting (Apr 5 to 10)**; the finished work is presented at the defense (Module 16). Apr 9 is a holiday, so plan around it |
| Submission | Repository URL on the learning platform; be ready to run `python -m pytest -q` and `docker compose up --build` live |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Structure and application factory | 10 | Folder tree matches; `create_app(config_class)`; config from environment |
| Layering (MVC + service layer) | 20 | No SQL or Redis in controllers; no Flask in services or models; dependencies injected |
| Models and migrations | 15 | At least 3 models with a relationship; migration files committed; works from an empty database |
| Redis: caching and a third concept | 15 | Cache-aside with TTL and invalidation; limiter or async job; fails open |
| Validation, errors and monitoring | 10 | 400/404/500 handled without stack traces; `/health`; JSON logs with timing |
| Tests | 20 | At least 8 passing tests across services, cache and routes; separate test DB and `fakeredis` |
| Docker and repo quality | 10 | Fresh clone runs; `ruff` clean; at least 15 commits; no secrets; README |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `flask db migrate` says "No changes detected" | Models not imported when Alembic ran | Import all models in `app/models/__init__.py`, and import `app.models` in `create_app` or the blueprints |
| `Target database is not up to date` when running `migrate` | You have not applied the last migration | Run `flask --app app db upgrade`, then `migrate` again |
| `Can't locate revision identified by '...'` | The database was created by a migration you do not have | Match the `migrations/` folder to the database, or recreate the dev database |
| `sqlalchemy.exc.OperationalError ... no such table` | Migrations not applied | `flask --app app db upgrade` (and `seed`) |
| `RuntimeError: Working outside of application context` | `db.session` used outside an app context | In tests, use the `app` fixture; in a script, use `with app.app_context():` |
| `ImportError: cannot import name 'db' from partially initialized module` | Circular import | Keep `db` in `extensions.py`; import blueprints inside `create_app` |
| Test uses real Redis or data from your dev database | `TestConfig` not used, or the cache not replaced | `create_app(TestConfig)` and set `app.extensions["cache"]` to a `fakeredis`-backed `CacheService` |
| `AssertionError` on `X-Cache` order in route tests | Cache not cleared between tests, or a leftover key | Create a fresh `FakeRedis` in each fixture |
| `DetachedInstanceError` | Using an ORM object after the session was closed | Return plain dicts from the cache path, or read what you need inside the request |
| `TypeError: Object of type Decimal is not JSON serializable` | A `Decimal` in cached or returned data | Convert with `str(...)` as in `to_dict` |
| `gunicorn: Failed to find attribute 'create_app'` | Wrong target | Use `"app:create_app()"` with the parentheses, in quotes |
| Container starts but no tables | `migrations/` missing from the image or `db upgrade` not run | Commit `migrations/`; check `command:` runs the upgrade; check `docker compose logs web` |
| `OperationalError (1045)` or `(2003)` in Docker | Password mismatch with an old volume, or the database was not ready | `docker compose down -v` (data loss), then up; check the health check |
| `ruff` reports `I001` (imports not sorted) | Import order | `ruff check --fix .` |
| Pages show a stack trace to users | Debug mode is on | Set `debug` off and use the error handlers (production runs with gunicorn, not `flask run --debug`) |

### Stretch Goal (optional)

Add **one background job** with **RQ** and Redis, for example "generate a low-stock report" that the web request enqueues and a **worker** container runs. Make the job **idempotent** (running it twice gives the same result). Add a new `worker` service to Compose that runs the RQ worker, and write one test that checks the job function directly. Document your choice in a short **ADR-003** (RQ vs. running the job inside the request).

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** Which statement correctly follows the layering rule?

- A. Controllers run SQL queries directly for speed
- B. Models call `request.form` to read user input
- C. Services call Flask's `render_template`
- D. Controllers call services, and services use models and the cache

**Correct Answer: D**
That is the one-way flow: controller to service to model. A, B and C each let a layer reach into one it should not know about.

---

**Question 2.** What is the main benefit of `create_app(config_class)`?

- A. It makes Flask run faster
- B. It lets you build differently configured apps, such as a test app with in-memory SQLite and a production app from environment settings
- C. It removes the need for a database
- D. It is required for gunicorn to start

**Correct Answer: B**
A factory builds the app on demand from a config. D is a distractor: gunicorn can run a plain `app` object, and the factory simply makes testing and configuration easier.

---

**Question 3.** You add a `supplier_id` column to the `Item` model. Which sequence is correct?

- A. Edit the model; run `flask db migrate -m "add supplier"`; **read** the generated script; run `flask db upgrade`; commit the migration file
- B. Edit the model; run `docker compose down -v`
- C. Edit the database by hand and hope the model matches
- D. Delete the `migrations/` folder and start over

**Correct Answer: A**
Migrations make schema changes reviewable and repeatable. B works but destroys your data, which is exactly what migrations avoid.

---

**Question 4.** Look at this test. Why does it need no running Redis server?

```python
@pytest.fixture
def app():
    app = create_app(TestConfig)
    app.extensions["cache"] = CacheService(fakeredis.FakeRedis(decode_responses=True))
    ...
```

- A. Redis is disabled in all Flask apps
- B. It replaces the real cache with `fakeredis`, an in-memory stand-in, thanks to the service receiving its cache from outside
- C. Tests never use caching
- D. The test database stores the cache

**Correct Answer: B**
Dependency injection lets the test substitute the collaborator. D is wrong because the database and the cache are separate things.

---

**Question 5.** (Design reasoning) `/health` returns HTTP **200** with `"status": "degraded"` when Redis is down, but HTTP **503** with `"status": "error"` when the database is down. Why is this a sensible design?

- A. The database is optional, and Redis is required
- B. Both statuses should always be 200
- C. Redis is only an accelerator and the app still works without it, but without the database the app cannot do its job, so a load balancer should stop sending it traffic
- D. Both should always be 503

**Correct Answer: C**
It matches the source-of-truth idea: the database is essential, and the cache is not. A reverses that.

---

**Question 6.** (Short scenario) A route test passes, but the same behavior is broken for real users when Redis is down. What did the test miss, and how would you test it?

**Model Answer:** The test only covered the "Redis is up" path. Add a test that builds the service or app with a cache that is **unavailable** (for example, `CacheService(None)` or a fake client that raises `redis.RedisError`) and asserts that the page or API still returns data (a `MISS`) instead of failing. Failing open is behavior, and it needs its own test.

---

**Question 7.** (Short scenario) A teammate writes a service method that calls `flash()` and `redirect()`. What is wrong, and how would you restructure it?

**Model Answer:** `flash` and `redirect` belong to the web layer, so using them in a service breaks the layering rule and makes the method hard to test without Flask. The service should **return data or raise exceptions** (such as `ValidationError` or `LookupError`). The **controller** catches those, calls `flash(...)`, and returns the `redirect(...)`.

---

**Question 8.** Which set of tests gives the best protection for the effort in a small Flask app with a service layer?

- A. Only route tests, since users use routes
- B. No tests, since the app works
- C. Mostly service tests (rules, validation, cache), a few model tests, and a few route tests
- D. Only tests for the templates

**Correct Answer: C**
Services hold the business rules and are fast to test with fakes. A is a tempting but slower and more fragile approach, because route tests need the whole stack.
