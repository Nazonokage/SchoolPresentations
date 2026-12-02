# Module 14 — Tech Stacks: Compare and Justify (and Write ADRs)

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 14 of 16 (Final term) |
| Calendar window | Week 14, Mar 29 to Apr 3, **first of 2 meetings**. (The second meeting starts Module 15.) |
| Meetings | 1 meeting of about 3 hours. This module can run **self-paced** (slides plus the quiz in Section F) to free up lab time, if your instructor chooses |
| Meeting split | **About 60 minutes:** stacks and how to choose (your instructor's deck for this module). **About 60 minutes:** ADRs and comparing our stack. **Remaining time:** repo skeleton check and questions |
| Estimated study time | About 3 hours in class (or self-paced) + 4 hours after class (skeleton and ADRs) |
| Tools needed | Git, Python 3.12+, Docker Desktop, VS Code, your project documents from Modules 12 and 13 |
| Due at this meeting | **Your repository skeleton** (app factory, MVC folders, Docker files carried over from the midterm), built over Holy Week. Your Module 13 deliverable is also due |
| Focus of this module | **Compare, decide, and write the decision down.** Then give your final project a clean place to start |

> This guide extends your instructor's slides for this module. If a stack's description differs from the slides, **follow your instructor's slides**.

### Learning Objectives

By the end of this module, you will be able to:

1. **Define** a tech stack and **name** its core layers.
2. **Recognize** common stacks (MERN, MEAN, LAMP, LEMP, Django, Rails, JAMstack, Spring Boot, .NET, Python AI, serverless, mobile, DevOps/data, GraphQL) and **state** what each is typically used for.
3. **Compare** our stack (Flask + MySQL + Redis + Docker) with LAMP and one other stack, on stated criteria.
4. **Write** an **Architecture Decision Record (ADR)** with Title, Status, Context, Decision and Consequences.
5. **Create** a clean repository skeleton with an application factory, MVC folders and Docker files.
6. **Compare** a modular monolith with microservices, and describe the roles of an API gateway and service discovery.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Stack layers, the decision process, SQL vs. NoSQL, weighted matrices | Module 13 |
| LAMP as the A-M-P in XAMPP | Module 4 |
| Docker, Compose, `.env.example` | Modules 5 and 6 |
| Layering: controllers call services, services use models | Modules 9 and 11 |
| Scaling Plan and the "applies / trigger" style of reasoning | Modules 12 and 13 |

### What You Will Produce

1. A **repository skeleton** for your final project (due at this meeting).
2. **ADR-001: Why this stack**, and **ADR-002**, a second decision of your choice (SQLAlchemy over raw SQL, Redis over in-process caching, or Redis/RQ vs. RabbitMQ for background jobs). Both go in `docs/adr/`.
3. A short **stack comparison** that backs up ADR-001.

---

## B. Main Lesson

### B1. What a Stack Is (Recap) and How a Request Travels

A **tech stack** is the combination of technologies that make up an application. Every web stack answers the same questions in different ways:

| Layer | Question it answers | Examples |
|---|---|---|
| **Client / front end** | What does the user see? | HTML/CSS/JS, React, Angular, Jinja2 templates, a mobile app |
| **Web server / gateway** | Who accepts the connection? | Apache, nginx, gunicorn |
| **Application / back end** | Where do the rules live? | Flask, Django, Rails, Spring Boot, ASP.NET Core, Node.js with Express |
| **Data** | Where is data stored? | MySQL, PostgreSQL, MongoDB, Redis |
| **Infrastructure and delivery** | How does it run and ship? | Docker, Kubernetes, cloud services, CI/CD |

```mermaid
flowchart LR
    C[Client<br/>browser or app] --> W[Web server<br/>nginx or gunicorn]
    W --> A[Application<br/>Flask routes and services]
    A --> D[(Data<br/>MySQL)]
    A --> R[(Cache<br/>Redis)]
```

> **Design lens:** a stack is a set of **interlocking decisions**. A choice in one layer (for example, the language) limits the others (the frameworks and libraries available). That is why you choose them **together**.

### B2. Common Stacks at a Glance

Know what each is **typically used for** and **what to watch out for**. Descriptions here are general; real projects mix and match.

| Stack | What it is | Typical use | Watch out for |
|---|---|---|---|
| **MERN** | MongoDB, Express, React, Node.js | JavaScript on both client and server; rich single-page apps | Flexible data without a fixed schema can drift; you must enforce structure yourself |
| **MEAN** | MongoDB, Express, Angular, Node.js | Like MERN, with Angular as the front-end framework | Angular has a steeper learning curve for beginners |
| **LAMP** | Linux, Apache, MySQL, PHP (the "P" can also be Perl or Python) | A very common, widely hosted way to run dynamic websites | Older PHP code can be messy; you must manage structure yourself |
| **LEMP** | Like LAMP, with **nginx** instead of Apache | Same uses, often chosen for handling many concurrent connections | Slightly different configuration |
| **Django** | Python web framework that is "batteries included" (ORM, admin, auth) with a database such as PostgreSQL | Content-heavy sites, apps that need an admin panel quickly | More conventions to learn; heavier than a micro framework |
| **Rails** | Ruby on Rails, "convention over configuration" | Fast development of database-backed web apps | A smaller ecosystem than some others; "magic" can confuse beginners |
| **JAMstack** | JavaScript, APIs, Markup: pre-built static pages served from a CDN, with APIs for dynamic parts | Blogs, documentation, marketing sites | Not ideal for heavily personalized pages |
| **Spring Boot** | Java framework for production-grade services | Large organizations, banking, enterprise systems | A lot of setup and Java ceremony for small projects |
| **.NET** | C# with ASP.NET Core | Organizations that use the Microsoft ecosystem | Tooling and hosting choices tied to that ecosystem |
| **Python AI** | Python with libraries for data and machine learning, often served through an API | Data science, ML features, notebooks, prototypes | Models need data, compute and careful deployment |
| **Serverless** | Small functions run on demand by a cloud provider, with managed storage and queues | Bursty workloads, event handlers, little server management | **Vendor lock-in**, cold-start delays, harder local debugging |
| **Mobile** | Native (Swift, Kotlin) or cross-platform (React Native, Flutter) | Apps installed on phones | Two platforms to support; store review processes |
| **DevOps / data** | Docker, Kubernetes, CI/CD, infrastructure as code; pipelines and warehouses for data | Running and releasing software; analytics | Operational complexity can exceed the app's real needs |
| **GraphQL** | An API style where the client asks for **exactly the fields** it needs | Apps with many clients or complex, nested data | More server-side complexity; caching is harder than with simple REST URLs |

**REST vs. GraphQL (short).** In a **REST** API, each URL is a resource (`GET /items/42`), and the server decides what the response contains. In **GraphQL**, there is usually one endpoint, and the client sends a query describing the shape of data it wants. GraphQL reduces over- and under-fetching, at the cost of a more complex server.

#### Modular Monoliths and Microservices

A **modular monolith** is one application and one deployment, organized into clear internal modules. A **microservices** architecture splits parts of the system into separately deployed services that communicate over a network. Services may be owned and scaled independently, but each adds network failures, deployment work, monitoring and data-consistency decisions.

| Choice | What changes | Good fit | Main cost |
|---|---|---|---|
| **Modular monolith** | One application; modules have clear responsibilities and interfaces | One small team, one product, shared release needs | Modules can become tightly coupled if boundaries are ignored |
| **Microservices** | Separate deployments and APIs; services can scale or release independently | Distinct teams or workloads with a real need for independent change or scaling | More operations, network failure modes, service-to-service security and data coordination |

An **API gateway** is a front door that routes client requests to the right service and can centralize a few cross-cutting checks. **Service discovery** lets services find healthy instances by a stable name as machines start, stop or move. A load balancer distributes requests among instances; it does not decide the system's service boundaries.

For this course's final project, prefer the modular monolith unless a written requirement justifies a split. A larger user count alone is not a reason to create microservices. Use an ADR to name the trigger that would make a split worthwhile and the operational cost you accept. The [Part 1](../Back%20100%2B%20System%20Design%20Concepts%20Explained%20%E2%80%94%20Part%201.md) and [Part 2](../100%2B%20System%20Design%20Concepts%20For%20Beginners%20-%20Part%2002.md) transcripts introduce service boundaries, gateways and discovery.

**Common mistake:** treating a stack name as a quality ranking. "MERN is modern, LAMP is old" is not an argument. "Our team knows Python and the data is relational" is.

### B3. How to Choose (Short Checklist)

You met the decision process in Module 13. Use these questions as a checklist:

| Question | Why it matters |
|---|---|
| What does the **data** look like (relational, documents, graphs, files)? | Determines the database family |
| What are the **non-functional requirements** (speed, users, uptime)? | Drive caching, scaling and hosting |
| What does the **team already know**, and how long do we have? | A stack you can finish beats a stack you cannot |
| How easy is it to **run, test and deploy** (for us: in Docker on a laptop)? | Reproducibility is a requirement for the final defense |
| What is the **ecosystem** like (libraries, docs, community)? | Problems are easier when others have solved them |
| What does it **cost**, and what is the **lock-in**? | Avoid surprises later |
| What are we **giving up**? | Every choice has a price, and an ADR records it |

### B4. Our Stack vs. LAMP vs. Django

You will compare **our stack** with **LAMP** and **one other** (this guide uses **Django with PostgreSQL**; you may pick another that is relevant to you).

| Criterion | **Our stack** (Flask + MySQL + Redis + Docker) | **LAMP** (Linux, Apache, MySQL, PHP) | **Django + PostgreSQL** |
|---|---|---|---|
| Language | Python | PHP | Python |
| Framework style | **Micro framework**: you choose the pieces (ORM, migrations, structure) | Often plain PHP or a framework such as Laravel | **Batteries included**: ORM, admin, auth, migrations built in |
| Web server | gunicorn (behind nginx if needed) | Apache | gunicorn or similar (behind nginx if needed) |
| Database | MySQL (relational) | MySQL (relational) | PostgreSQL (relational) |
| ORM / migrations | SQLAlchemy + Alembic (Flask-Migrate) | Depends on the framework | Built-in ORM and migrations |
| Caching | Redis (explicit, cache-aside) | Often file or Memcached, or Redis | Cache framework with several backends, including Redis |
| Deployment | Docker Compose; portable | Often shared hosting or manual server setup | Containers or a server with a process manager |
| Strengths | Flexibility, a clear picture of every layer, a good fit for learning design | Very widely available hosting, huge amount of existing code and tutorials | Fast to a working app; a lot is included and consistent |
| Trade-offs | You assemble and maintain the structure yourself; more decisions | Structure and tooling vary widely; harder to keep consistent | Heavier and more opinionated; less room to choose pieces |
| Fit for our project | **Good**: teaches layering and trade-offs; small scope | Possible, but the team knows Python | Possible, but hides the layers we are asked to design ourselves |

> **Design lens:** the **best** answer to "why this stack?" is rarely "it is the best." It is: *"It fits our requirements and constraints, here is what we gave up, and here is what would make us reconsider."*

**Common mistake:** a comparison with only **positive** remarks about your own choice. A credible comparison lists real strengths of the alternatives.

### B5. Architecture Decision Records (ADRs)

An **ADR** is a **short document that records one important design decision and the reasons for it.** A year from now (or at your defense tomorrow), nobody remembers *why* you chose MySQL over MongoDB. An ADR remembers for you.

**Short ADR format:**

| Section | What goes in it |
|---|---|
| **Title** | A number and a short phrase: `ADR-001: Use Flask, MySQL, Redis and Docker` |
| **Status** | `Proposed`, `Accepted`, `Deprecated` or `Superseded by ADR-00X` |
| **Context** | The situation, requirements and constraints that force a decision. The **alternatives** considered |
| **Decision** | What we chose, in one or two clear sentences |
| **Consequences** | What happens as a result: **good and bad**, and what we must now do or watch |

**Rules for good ADRs:**

- **One decision per ADR.** Keep it to about a page.
- **Name the alternatives** you rejected and why.
- **Include negative consequences.** An ADR with only good news is a sales pitch.
- **Do not rewrite history.** If a decision changes, write a new ADR and mark the old one `Superseded`.
- Store ADRs as plain files in Git: `docs/adr/0001-use-flask-mysql-redis-docker.md`.

**Worked example: ADR-001 (Why this stack).**

~~~markdown
# ADR-001: Use Flask, MySQL, Redis and Docker for the Sari-Sari Tracker

## Status
Accepted

## Context
We are building an inventory tracker for a small store. Requirements: relational
data (categories, items, sales), correct stock counts (NFR-3), item lookup under
300 ms (NFR-1), and a project that runs from a fresh clone with one command.
Constraints: a two-person team who know Python, about six weeks, and no cloud budget.
Options considered:
1. LAMP (PHP and MySQL): widely available, but nobody on the team knows PHP.
2. Django with PostgreSQL: productive, but its built-in features hide the layering
   we are asked to design and defend.
3. Flask with MySQL, Redis and Docker: matches our skills and requirements.

## Decision
We will use Flask (MVC with a service layer), MySQL through SQLAlchemy, Redis for
caching and sessions, and Docker Compose for running everything.

## Consequences
- Good: relational integrity for stock; fast cached lookups; reproducible setup;
  we can explain every layer.
- Bad: we must assemble structure ourselves (app factory, blueprints, services),
  and Flask gives us no admin panel, so we will not have one.
- We will revisit this if the project needs real-time features or much higher scale.
~~~

**Second ADR (choose one for ADR-002):**

| Option | Question it answers | Typical alternatives to discuss |
|---|---|---|
| **SQLAlchemy vs. raw SQL** | Why use an ORM when we already know SQL? | Raw SQL with PyMySQL; a micro-ORM |
| **Redis vs. in-process caching** | Why a separate cache service? | A Python dictionary or `functools` cache inside the app; no cache at all |
| **Redis/RQ vs. RabbitMQ** | How should background jobs run? | RQ with Redis (simple, already in the stack) vs. RabbitMQ (a dedicated broker with more features) |

> **Design lens:** the best ADR-002 choices are ones where the **other option is actually reasonable**. For example, "an in-process cache is simpler and fine with one container, but it does not work with two containers (each would have its own copy), so we use Redis." That is a real trade-off.

**Common mistakes:**

- Writing the ADR **after** the code to justify it, and skipping the alternatives.
- A Decision with no Consequences, or consequences that are only advertising.
- Burying ADRs in a long document instead of one file per decision.

### B6. The Repository Skeleton

A **skeleton** is the empty structure of your final project: folders, config and a tiny working app, **before** the features. Building it first gives you a place for every file and a working base to run tests against.

**Target structure (from the course outline):**

```text
project/
├── app/
│   ├── __init__.py        # create_app()
│   ├── config.py
│   ├── extensions.py      # db, migrate
│   ├── models/            # M: SQLAlchemy models
│   ├── controllers/       # C: Flask blueprints
│   ├── templates/         # V: Jinja (Flask's default name)
│   ├── services/          # business logic, Redis caching
│   └── static/
├── migrations/            # created by Flask-Migrate in Module 15
├── tests/
├── docs/                  # UML, ERD, ADRs, scaling plan
│   └── adr/
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── requirements.txt
└── README.md
```

| Piece | Purpose |
|---|---|
| **Application factory** (`create_app()`) | Builds the app from a **config**, so tests and Docker can create differently configured copies |
| `config.py` | A `Config` base class and a `TestConfig`; secrets come from **environment variables** |
| `extensions.py` | `db` and `migrate` objects created **without** an app, then attached in `create_app` (avoids circular imports) |
| `models/`, `controllers/`, `services/`, `templates/` | The M, C, service layer and V of your design |
| `migrations/` | Version-controlled schema changes (Alembic) |
| `docs/adr/` | Your decision records |

The skeleton's code, which you will type in Drill 1, is deliberately small. A home page and a `/health` route prove that the factory, blueprint and templates are wired correctly.

**Common mistake:** putting everything in one `app.py` again. The point of the skeleton is the folders and the factory.

### B7. Eight System Design Concepts Thread

No concept is implemented in this module. How this module supports them:

- **Caching and statelessness:** the skeleton reads `REDIS_URL` from the environment and creates the Redis client in `create_app`, so every copy of the app can share the same cache and sessions.
- **Monitoring:** the `/health` route is the **seed** of the real health check you build in Module 15.
- **Load balancing and replication (analysis):** a stack comparison and your ADRs are where you record *why* you did not use them yet.

---

## C. Analogies and Use Cases

### Analogies

**1. A tech stack is the full set of tools for a trade.**
A carpenter's stack is saw, hammer, plane and measuring tape, and a tailor's is a sewing machine, scissors and chalk. Neither is "better." The trade decides, and tools must work **together**. A tailor with a hammer gets nowhere.
*Design lesson: choose the tools as a set for the job.*

**2. An ADR is the barangay's minutes of the meeting.**
When a decision is made ("we will repair the covered court first, not the road"), the secretary writes down what was decided, why, and what was postponed. Three years later, when a new captain asks "why did we not fix the road?", the minutes answer without anyone guessing.
*Design lesson: write decisions down while the reasons are fresh.*

**3. A repo skeleton is the empty shelving of a new store.**
Before stocking, the owner decides where drinks, snacks and canned goods go, and labels the shelves. Stocking is then fast, and anyone can find anything. If you stock first and organize later, you spend the opening week hunting for things.
*Design lesson: structure first makes everything after it faster.*

### Use Cases

**1. A startup choosing a stack.** The founders know JavaScript, need a fast MVP and expect rich interactivity. They pick a JavaScript-based stack and write an ADR listing Python alternatives and why they were set aside. Two years later, a new engineer reads the ADR and understands the constraints instead of assuming a mistake.
*Design lesson: decisions made under constraints look odd without their context.*

**2. A school portal updating its technology.** The portal began as LAMP on shared hosting. When the team needs automated testing and containers, an ADR records the move to a framework with an ORM, what was gained, and what the migration will cost.
*Design lesson: an ADR is also how you document change, with a new ADR marking the old one superseded.*

**3. A serverless experiment.** A team uses serverless functions for a once-a-month report. The ADR records the benefit (pay per run) and the consequences (cold start delays, provider lock-in), and that the main app stays on containers.
*Design lesson: you can mix approaches, and the trade-offs belong in writing.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- A **stack** is made of layers (client, web server, application, data, infrastructure) that must work together.
- Know what each common stack is **typically used for** and its main caveat; none is "the best."
- Compare stacks on **stated criteria** (language, framework style, ORM, caching, deployment, strengths, trade-offs), and include honest weaknesses of your own choice.
- An **ADR** has **Title, Status, Context, Decision, Consequences**, covers **one decision**, names **alternatives**, and includes **negative consequences**.
- Never edit history: **supersede** an ADR with a new one.
- The **skeleton** uses an **application factory**, config from the environment, and MVC folders with a service layer, plus a working `/health` route.
- Keep `extensions.py` separate to avoid circular imports.

### FAQs

**1. Do I have to compare with exactly Django, or can I pick another stack?**
You must compare our stack with **LAMP and one other**. Django is the suggested one because it is also Python. You may choose another if you can explain the comparison on the same criteria.

**2. How long should an ADR be?**
About one page. If you need more, you are probably recording more than one decision. Split it.

**3. Is the status always "Accepted"?**
For decisions you have made, yes. Use `Proposed` while a decision is still being discussed, and `Superseded` when a later ADR replaces it.

**4. Why does the skeleton create the extensions outside the app?**
`db = SQLAlchemy()` is created once in `extensions.py`, and `db.init_app(app)` attaches it inside `create_app`. That lets models import `db` without importing the app (which would cause a circular import) and lets tests create several differently configured apps.

**5. `flask --app app run` says "Could not import app" or "Failed to find Flask application." What should I check?**
Run the command from the project root (the folder that contains `app/`), check that `app/__init__.py` defines `create_app`, and read the first error line, since a typo or a missing package (such as `flask_sqlalchemy`) is the usual cause.

**Next up:** In **Module 15** you will build the whole application on your skeleton: models, services, controllers, migrations, Redis caching, monitoring and tests.

---

## E. Guided Drills / Code Projects

> **This module is lab-first for the skeleton, and writing-based for the ADRs.** If your instructor runs this module self-paced, Drills 2 and 3 become your main work.

### Lab Session Plan

| Time | Activity | Where |
|---|---|---|
| 0:00 to 1:00 | Stacks and how to choose (slides) | In class |
| 1:00 to 2:00 | ADRs and our stack comparison | In class |
| 2:00 to 3:00 | **Drill 1** check: show your skeleton running; fix problems | In class (lab) |
| Holy Week (before this meeting) | Build the skeleton (**Drill 1**) | After class / async |
| After class | **Drills 2 and 3:** ADR-001, ADR-002 | After class / async |

**Lab PC tips:** `pip install` and Docker image downloads need internet. Keep the project in a flash drive or cloud folder, and push to GitHub often.

### Drill 1 (Guided): Build the Repository Skeleton

This is the work you do over Holy Week, and you demonstrate it at this meeting.

**Step 1.** Create the project and a virtual environment.

```powershell
mkdir sari-sari-tracker
cd sari-sari-tracker
git init
py -m venv .venv
.venv\Scripts\Activate.ps1
mkdir app, app\controllers, app\models, app\services, app\templates, app\static, tests, docs, docs\adr
```

```bash
mkdir sari-sari-tracker && cd sari-sari-tracker
git init
python3 -m venv .venv
source .venv/bin/activate
mkdir -p app/controllers app/models app/services app/templates app/static tests docs/adr
```

(Use your own project name.)

**Step 2.** Create `requirements.txt`, then install.

```text
Flask>=3.1,<4
Flask-SQLAlchemy>=3.1,<4
Flask-Migrate>=4.0,<5
PyMySQL>=1.1,<2
redis>=5
gunicorn>=23
pytest>=8
fakeredis>=2.20
```

```powershell
pip install -r requirements.txt
```

**Step 3.** Create `app/config.py`:

```python
import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///dev.db")
    REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    REDIS_URL = None
```

**Step 4.** Create `app/extensions.py`:

```python
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
migrate = Migrate()
```

**Step 5.** Create `app/__init__.py` (the application factory):

```python
import redis
from flask import Flask

from .config import Config
from .extensions import db, migrate


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    if app.config.get("REDIS_URL"):
        app.extensions["redis"] = redis.Redis.from_url(
            app.config["REDIS_URL"], decode_responses=True)

    from .controllers.main import bp as main_bp
    app.register_blueprint(main_bp)
    return app
```

**Step 6.** Create an empty `app/controllers/__init__.py`, `app/models/__init__.py`, `app/services/__init__.py` and `tests/__init__.py`. Then create `app/controllers/main.py`:

```python
from flask import Blueprint, jsonify, render_template

bp = Blueprint("main", __name__)


@bp.route("/")
def home():
    return render_template("home.html")


@bp.route("/health")
def health():
    return jsonify(status="ok")
```

**Step 7.** Create `app/templates/home.html`:

```html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Sari-Sari Tracker</title></head>
<body>
  <h1>Sari-Sari Tracker</h1>
  <p>The skeleton is running.</p>
</body>
</html>
```

**Step 8.** Create `tests/test_smoke.py`, and run the test:

```python
from app import create_app
from app.config import TestConfig


def test_home_and_health():
    client = create_app(TestConfig).test_client()
    assert client.get("/").status_code == 200
    assert client.get("/health").get_json() == {"status": "ok"}
```

```powershell
python -m pytest -q
```

```text
.                                                                        [100%]
1 passed in 1.77s
```

(The timing will differ.)

**Step 9.** Run the app in development, then open `http://127.0.0.1:5000` and `http://127.0.0.1:5000/health`.

```powershell
flask --app app run --debug
```

```text
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
```

You should see the home page text and `{"status":"ok"}`. Press `Ctrl+C` to stop. (Debug mode is for **development only**.)

**Step 10.** Carry over your Docker files from the midterm, adapted to the factory. The key changes are the `gunicorn` target `app:create_app()` and the environment variables.

`Dockerfile`:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --create-home appuser
USER appuser
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:create_app()"]
```

`.env.example`:

```text
DB_NAME=sari_sari
DB_USER=tindahan
DB_PASSWORD=change_me
DB_ROOT_PASSWORD=change_me_too
SECRET_KEY=change_me_again
```

`docker-compose.yml`:

```yaml
services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      DATABASE_URL: mysql+pymysql://${DB_USER}:${DB_PASSWORD}@db:3306/${DB_NAME}
      REDIS_URL: redis://redis:6379/0
      SECRET_KEY: ${SECRET_KEY}
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started

  db:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: ${DB_ROOT_PASSWORD}
      MYSQL_DATABASE: ${DB_NAME}
      MYSQL_USER: ${DB_USER}
      MYSQL_PASSWORD: ${DB_PASSWORD}
    volumes:
      - dbdata:/var/lib/mysql
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "127.0.0.1", "--silent"]
      interval: 5s
      timeout: 5s
      retries: 12
      start_period: 20s

  redis:
    image: redis:7

volumes:
  dbdata:
```

Copy your `.dockerignore`, `.gitignore` (with `.env`, `.venv/`, `instance/`, `*.db`) and `.gitattributes` from the midterm. Note that there is **no `schema.sql`** now: Alembic migrations (Module 15) create the tables. Passwords with special characters must be **URL-encoded** inside `DATABASE_URL`, so use simple passwords for now.

**Step 11.** Create `.env` from `.env.example`, then run the container.

```powershell
Copy-Item .env.example .env
docker compose up --build
```

Open `http://localhost:5000/health`. **Expected:** `{"status":"ok"}`.

**Step 12.** Write a short `README.md` (what it is, how to run with and without Docker, folder map), then commit and push.

```powershell
git add .
git commit -m "Add repository skeleton with application factory and Docker files"
```

**Checks:** `pytest` passes; `flask --app app run --debug` shows the home page; `docker compose up --build` serves `/health`; the folder layout matches section B6; no `.env`, `.venv/` or `dev.db` are committed.

### Drill 2 (Semi-Guided): ADR-001, Why This Stack

Create `docs/adr/0001-why-this-stack.md` for **your own project**. Fill in the placeholders; do not copy the example text.

~~~markdown
# ADR-001: <your decision, in one line>

## Status
Accepted

## Context
<Your project's requirements and constraints, in 4 to 6 sentences.
Mention at least two NFRs by their IDs and the team skills and time you have.>
Options considered:
1. LAMP: <one strength, one reason it was not chosen>
2. <Your second comparison stack>: <one strength, one reason it was not chosen>
3. Flask + MySQL + Redis + Docker: <why it fits>

## Decision
<One or two sentences.>

## Consequences
- Good: <at least two>
- Bad: <at least two honest costs>
- We will revisit this if: <a concrete trigger>
~~~

Also fill in a **comparison table** (like section B4) for the three options on **at least 6 criteria**, and save it in `docs/stack-comparison.md`.

**Checks:** every section is filled; the comparison names real **strengths of the alternatives**; there are at least **two negative consequences**; the trigger is concrete.

### Drill 3 (Challenge): ADR-002 and a Complete Decision Trail

**Requirements.** Write **ADR-002** on **one** of the three topics in section B5, in `docs/adr/0002-<short-name>.md`.

**Acceptance criteria:**

- Follows the five-part ADR format.
- **Context** names at least two alternatives, and why each is reasonable in some situation.
- **Decision** is one or two clear sentences.
- **Consequences** include at least **two good** and **two bad** points, and a **trigger** to revisit.
- ADR-002 **links to ADR-001** (for example, "builds on ADR-001").
- It is tied to a **requirement** from your design document (an NFR or a feature).
- Your README has a short **"Decisions"** section listing the ADRs with links.
- All ADRs have a **Status** line.
- At least 3 commits across Drills 1 to 3.

**Hints (not full answers):** for the SQLAlchemy ADR, think about migrations, safety, testing and N+1. For the Redis ADR, think about what happens with **two** web containers. For the queue ADR, think about the infrastructure you already run and how many moving parts you can maintain.

### Graded Deliverable: Repo Skeleton and ADRs

| Item | Details |
|---|---|
| Output | **Repository skeleton** (due at this meeting), plus **ADR-001, ADR-002** and a stack comparison |
| Contents | A GitHub repository with the structure in section B6 (app factory, MVC folders, Docker files, README), a passing smoke test, `docs/adr/0001-*.md`, `docs/adr/0002-*.md` and `docs/stack-comparison.md` |
| Due | **Skeleton:** at the start of this meeting (Mar 29 to Apr 3). **ADRs and comparison:** by the start of your next meeting (the first Module 15 build lab), unless your instructor sets a different time |
| Submission | Repository URL on the learning platform |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Skeleton structure and factory | 25 | Correct folders; `create_app()` and config from environment; `extensions.py`; blueprint registered |
| Skeleton runs (dev, tests, Docker) | 20 | `pytest` passes; `flask --app app run` works; `docker compose up --build` serves `/health` |
| ADR-001 and stack comparison | 25 | Five-part format; at least 3 options on 6 criteria; honest trade-offs; concrete trigger |
| ADR-002 | 15 | One decision; alternatives named; both good and bad consequences; linked to ADR-001 and a requirement |
| Repository hygiene | 10 | No secrets or `.venv/`; `.env.example` committed; README with run steps and Decisions section |
| Git history | 5 | At least 3 clear commits |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Error: Could not locate a Flask application` | Running from the wrong folder, or `create_app` missing | `cd` to the project root; check `app/__init__.py` |
| `ModuleNotFoundError: No module named 'flask_sqlalchemy'` | Requirements not installed in the active virtual environment | Activate `.venv`, run `pip install -r requirements.txt` |
| `ImportError: cannot import name 'db' from partially initialized module` | Circular import | Create `db` in `extensions.py` and import it from there; import blueprints **inside** `create_app` |
| `jinja2.exceptions.TemplateNotFound: home.html` | Templates in the wrong place | The folder must be `app/templates/` (Flask's default) |
| `pytest` says `ModuleNotFoundError: No module named 'app'` | Running from the wrong folder or missing `tests/__init__.py` | Run `python -m pytest` from the project root |
| `gunicorn: Failed to find attribute 'create_app'` or app not found | Wrong target | Use `"app:create_app()"` with the parentheses, in quotes |
| `OperationalError` for the database when starting in Docker | Database not ready, or wrong `DATABASE_URL` | Use the health check and `depends_on`; the host in the URL is `db` |
| Password with `@` or `#` breaks the URL | Special characters in `DATABASE_URL` | Use simple passwords for now (or URL-encode them) |
| ADR feels like a sales pitch | No real alternatives or negatives | Add an alternative that is genuinely reasonable, and at least two costs |
| Comparison table has only positives for your stack | Bias | Ask a classmate to list the strengths of the alternatives |

### Stretch Goal (optional)

Add a **third ADR** that records a decision you **rejected**, for example "We will not use sharding or a read replica yet," with its trigger. Rejected decisions are some of the most useful records, because they stop the same debate from repeating.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** (or as a self-paced check if your instructor runs this module from the slides). It covers the same concept areas as stack quizzes, without needing a computer.

**Question 1.** What does the **"M"** and the **"E"** in **MERN** stand for?

- A. MySQL and Express
- B. MongoDB and Express
- C. Memcached and Elixir
- D. MariaDB and Embedded

**Correct Answer: B**
MERN is MongoDB, Express, React and Node.js. A is the tempting wrong choice because MySQL is the database in LAMP, a different stack.

---

**Question 2.** What is the main difference between **LAMP** and **LEMP**?

- A. LEMP uses nginx instead of Apache
- B. LEMP uses a different database family
- C. LEMP cannot run PHP
- D. LEMP is only for mobile apps

**Correct Answer: A**
The "E" stands for the pronunciation of nginx ("engine-x"). The rest of the stack is usually the same, which is why B and C are wrong.

---

**Question 3.** A team needs a blog and documentation site with mostly static pages, delivered quickly to readers in many countries. Which approach fits best?

- A. A Spring Boot enterprise service with a sharded database
- B. A mobile app
- C. A JAMstack-style site with pre-built pages served through a CDN
- D. A real-time chat server

**Correct Answer: C**
Mostly static content benefits from pre-building and CDN delivery. A is far more infrastructure than the problem needs.

---

**Question 4.** Which statement about **serverless** is correct?

- A. There are no servers anywhere, so there are no costs
- B. Functions run on demand and you pay per use, but you accept cold-start delays and possible vendor lock-in
- C. It can only be used for mobile apps
- D. It replaces databases

**Correct Answer: B**
Serverless means you do not manage the servers; they still exist. A is a common misunderstanding of the name.

---

**Question 5.** (Design reasoning) An ADR for choosing Redis over a Python dictionary cache says only, "We chose Redis because it is better." What is the best improvement?

- A. Add a logo
- B. Delete the ADR
- C. Change the status to "Superseded"
- D. State the alternatives, for example: "An in-process cache is simpler, but each web container would keep its own copy, so a user could see different data depending on the container; Redis is shared." Then list the consequences, such as one more service to run

**Correct Answer: D**
A good ADR gives the context, the alternatives and the trade-offs. B removes the record, and C is wrong because the decision has not been replaced.

---

**Question 6.** Which of these is **not** one of the five parts of the short ADR format used in this course?

- A. Budget
- B. Status
- C. Context
- D. Consequences

**Correct Answer: A**
The format is Title, Status, Context, Decision, Consequences. Cost may appear inside Context or Consequences, but it is not a separate section.

---

**Question 7.** (Short scenario) Six months after ADR-001, the team moves to PostgreSQL. What should happen to ADR-001, and what should be written?

**Model Answer:** Do **not** edit or delete ADR-001, because it records why the earlier decision made sense at the time. Change its **Status** to `Superseded by ADR-00X`, and write a **new ADR** that explains the new context, the decision to use PostgreSQL, the alternatives considered and the consequences (including the migration cost).

---

**Question 8.** (Short scenario) You run `flask --app app run` and get `ImportError: cannot import name 'db' from partially initialized module 'app'`. What is the likely cause, and how does the skeleton design avoid it?

**Model Answer:** A **circular import**: `app/__init__.py` imports something that imports `db` from `app`, while `app` is still being initialized. The skeleton avoids it by defining `db` and `migrate` in a separate `extensions.py` (which imports nothing from the app), attaching them inside `create_app()` with `init_app`, and importing blueprints **inside** `create_app` after the extensions exist.
