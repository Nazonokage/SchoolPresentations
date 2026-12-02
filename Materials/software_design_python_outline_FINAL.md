# Software Design (Python / Flask) — Semester Outline (Final)

**Program:** BS Computer Engineering (BSCpE)
**Course:** Software Design (confirm exact code, units and lecture/lab split against your school's approved curriculum)
**Language / Framework:** Python 3 (3.12 or newer), Flask
**Format:** 16 modules across 4 terms (Prelim, Midterm, Pre-final, Final)
**Calendar:** Interface Computer College (Iloilo), **Second Semester AY 2026-2027** (Dec 1, 2026 to Apr 16, 2027)
**Status:** FINAL DRAFT — structure approved, ready for module generation (see open items in Section 15)

---

## At a Glance: The 16 Modules

| Term | Module | Title | Dates | Mtgs | Main output |
|---|---|---|---|---|---|
| **Prelim** | M1 | Intro to Software Design + Python I | Dec 1 to 5 | 2 | Lab sheet 1 |
| | M2 | Python II (OOP, modules, venv, exceptions) | Dec 7 to 12 | 1 | Lab sheet 2 |
| | M3 | Git Basics + Project Structure | Dec 14 to 18 | 1 | GitHub repo |
| | M4 | Flask, MVC Concept, XAMPP CRUD Mini Project | Jan 4 to 12 | 3 | Mini project |
| | | **Prelim Exam** | Jan 13 to 15 | | |
| **Midterm** | M5 | Docker Fundamentals | Jan 18 to 23 | 2 | Dockerfile |
| | M6 | Docker Compose: App + MySQL + Redis | Jan 25 to 30 | 2 | Working compose file |
| | M7 | Redis: Caching, Sessions, Rate Limiting | Feb 1 to 6 | 1 | Redis feature |
| | M8 | Midterm Project Demo | Feb 1 to 6, then exam window | 1 | Midterm project |
| | | **Midterm Exam** | Feb 8 to 10 | | |
| **Pre-final** | M9 | Design Principles, SOLID, Code Smells | Feb 12 to 13 | 1 | Audit report (done in College Week) |
| | M10 | UML and ERD; Design Document | Feb 22 to 27 | 2 | Draft design doc |
| | M11 | Design Patterns + ORM Concepts | Mar 1 to 6 | 2 | Pattern plan |
| | M12 | Planning & Scaling Part 1 + Proposal | Mar 8 to 13 | 1 | Proposal + Scaling Plan template |
| | | **Pre-final Exam** | Mar 15 to 17 | | |
| **Final** | M13 | Planning & Scaling Part 2 (RICE) | Mar 22 to 24 | 1 | Feature list + Scaling Plan draft |
| | M14 | Tech Stacks + ADRs | Mar 29 to Apr 3 | 1 | ADRs + repo skeleton |
| | M15 | Build Lab: MVC + ORM + Redis + Tests | Mar 29 to Apr 10 | 2 | Working MVC app with tests |
| | M16 | Laptop Deployment + Defense Prep | Apr 12 to 13 | 1 | Deployment-ready project |
| | | **Final Exam / Defense** | Apr 14 to 16 | | |

**Totals:** 4 modules per term, about 24 regular meetings plus 4 exam slots. Detailed content for each module is in Sections 7 to 10.

---

## 1. Course Description

This course introduces students to the principles and practice of designing maintainable and scalable software systems. Using Python and Flask, students move from basic scripting and Git, to a containerized web application with a database and cache, and finally to a cleanly structured full-stack application using MVC and an ORM (SQLAlchemy).

Design is taught by contrast: students first build a deliberately simple application, audit it against design principles, then refactor it into a well-architected system. The course also threads **eight core system design concepts** (caching, asynchronous processing, load balancing, replication, sharding, CDNs, monitoring, and CAP theorem trade-offs) through the modules, with a realistic split between what students *implement* and what they *analyze*.

## 2. CHED Context

Under CMO No. 87, s. 2017 (BS Computer Engineering), Software Design is a **standalone course**, not just a topic inside other subjects. Published curricula show that units vary by school: some list it as a 3-unit lecture-only course, others as 3 lecture + 3 lab hours (4 units), and others as 3 lecture + 1 lab units. Your section's lecture/lab split affects how much build time you really have.

Related content also appears in Software Engineering (SDLC, requirements, architecture), Operating Systems, Computer Networks and CpE Practice and Design courses. Systems Analysis & Design is more typical of BSIT/BSIS than BSCpE, so this outline covers its useful parts (requirements, UML, ERD, trade-off analysis) inside M10 to M14.

> Verify the course code, prerequisites and program-outcome mapping against **your school's approved curriculum** before finalizing the syllabus.

## 3. Course Outcomes

By the end of the course, students should be able to:

1. **Apply** Python fundamentals and Git to build and manage a small software project.
2. **Explain and apply** software design principles (cohesion, coupling, SOLID, DRY, KISS) and **non-functional requirements** (performance, reliability, security, maintainability).
3. **Model** a system using UML, ERD and Architecture Decision Records (ADRs).
4. **Apply** design patterns and the MVC architecture in a Python web application.
5. **Build** a containerized application using Docker and Docker Compose with a database and Redis.
6. **Evaluate** technology stacks and scaling concerns, and justify decisions in writing.
7. **Deliver and defend** a documented, tested, full-stack project.

## 4. Teaching Approach: "Build, Feel the Pain, Refactor"

| Term | Stack | Deliberately NOT yet |
|---|---|---|
| Prelim | Python, Git, Flask + XAMPP (MySQL), MVC as a *concept* | Docker, Redis, ORM |
| Midterm | Flask + MySQL + Docker + Redis, raw SQL | MVC structure, ORM |
| Pre-final | System design applied; audit of midterm code | New major features |
| Final | Flask + MVC + ORM + Docker + Redis, run on student laptop | — |

The final project is effectively a **redesign of the midterm project**. Students should be able to point at specific problems in their midterm code and explain how MVC, the ORM and design patterns fix them.

> **Assumption to confirm:** "No ORM" and "no MVC" apply to the midterm project; ORM and full MVC are required only in the final.

## 5. The Eight System Design Concepts Thread

Instead of cramming all eight into one lab, they are spread across the course. Students must **address all eight** in a written *Scaling Plan* and **implement at least three**.

| Concept | Taught in | Level | What students do |
|---|---|---|---|
| Caching | M7, M12 | **Implement** | Redis cache-aside with TTL |
| Monitoring | M12, M15 | **Implement** | `/health` endpoint, structured logging, request timing |
| Async processing | M12, M15 | Optional (stretch) | Background job with RQ + Redis |
| Rate limiting (part of statelessness) | M7, M12 | **Implement** (counts as the 3rd) | Redis counter with expiry |
| Load balancing | M12 | Instructor demo | nginx + 2 app containers in Compose (needs sessions in Redis) |
| Replication | M11, M12 | Analyze (ADR) | When read replicas help; replication lag |
| Sharding | M12 | Analyze (ADR) | Partition keys, hotspots, cross-shard queries |
| CDN | M12 | Analyze | What to cache at the edge (static assets) |
| CAP theorem | M12 | Analyze | Consistency vs. availability under partition; cache staleness |

**Scaling Plan (deliverable):** a section in the design doc covering all eight as "applies / doesn't apply, and why", tied to the project's non-functional requirements. Draft due at M13; final version due with the final design doc.

---

## 6. Calendar-Aligned Schedule

**Assumptions (please confirm):**
- The course runs in the **2nd semester, AY 2026-2027**.
- **2 meetings per week normally; 1 meeting in holiday weeks.** A "meeting" is about 3 hours.
- The Christmas break (Dec 19 to Jan 3) and College Week (Feb 15 to 19) have **no regular class**. Dec 17 (Year-End Activity) may be lighter or suspended.
- The written exam takes one meeting slot in each exam window.

### 6.1 Key Dates

| Event | Date |
|---|---|
| Start of Second Semester | Dec 1, 2026 |
| Christmas break | Dec 19 to Jan 3 |
| Resumption of classes | Jan 4, 2027 |
| **Preliminary Exam** | **Jan 13 to 15** (grades due Jan 20) |
| **Midterm Exam** | **Feb 8 to 10** (grades due Feb 17) |
| College Week | Feb 15 to 19 |
| **Pre-Final Exam** | **Mar 15 to 17** (grades due Mar 24) |
| Holy Week holidays | Mar 25 to 27 |
| Clearance signing | Apr 5 to 16 |
| **Final Exam** | **Apr 14 to 16** (grades due Apr 21) |
| End of School Year | Apr 16 |

### 6.2 Week-by-Week Plan

| Term | Wk | Dates | Mtgs | Module | Calendar notes |
|---|---|---|---|---|---|
| **Prelim** | 1 | Dec 1 to 5 | 2 | M1 Intro + Python I | Semester starts Dec 1 |
| | 2 | Dec 7 to 12 | 1 | M2 Python II | Dec 8 holiday |
| | 3 | Dec 14 to 18 | 1 | M3 Git + project structure | Dec 17 Year-End; Dec 18 holiday |
| | break | Dec 19 to Jan 3 | 0 | Optional Git practice | Christmas break |
| | 4 | Jan 4 to 9 | 2 | M4 Flask + MVC concept; SQL + XAMPP CRUD | Classes resume Jan 4 |
| | 5 | Jan 11 to 12 | 1 | M4 Mini-project lab + Prelim review | |
| | exam | Jan 13 to 15 | exam | **Prelim Exam** | |
| **Midterm** | 6 | Jan 18 to 23 | 2 | M5 Docker fundamentals | Mini project due |
| | 7 | Jan 25 to 30 | 2 | M6 Compose: App + MySQL + Redis | |
| | 8 | Feb 1 to 6 | 2 | M7 Redis; M8 project work | Feb 6 (Sat) Chinese New Year |
| | exam | Feb 8 to 10 | exam | **Midterm Exam** + project demo | |
| **Pre-final** | 9 | Feb 12 to 13 | 1 | M9 Principles, SOLID, smells | Feb 11 holiday |
| | CW | Feb 15 to 19 | 0 | Async: audit own midterm code | College Week |
| | 10 | Feb 22 to 27 | 2 | M10 UML + ERD + design doc | |
| | 11 | Mar 1 to 6 | 2 | M11 Patterns + ORM concepts | |
| | 12 | Mar 8 to 13 | 1 | M12 Planning & Scaling Pt 1 + proposal | Mar 10 Eid al-Fitr |
| | exam | Mar 15 to 17 | exam | **Pre-final Exam** | Mar 18 local holiday |
| **Final** | 13 | Mar 22 to 24 | 1 | M13 Planning & Scaling Pt 2, RICE | Holy Week starts Mar 25 |
| | HW | Mar 25 to 27 | 0 | Async: build repo skeleton | Holy Week |
| | 14 | Mar 29 to Apr 3 | 2 | M14 Tech Stacks + ADRs; M15 build lab | Skeleton due |
| | 15 | Apr 5 to 10 | 1 | M15 Build lab (continued) | Apr 9 Araw ng Kagitingan |
| | 16 | Apr 12 to 13 | 1 | M16 Deployment + defense prep | |
| | exam | Apr 14 to 16 | exam | **Final Exam / Project Defense** | School year ends Apr 16 |

**Total:** about 24 regular meetings plus 4 exam slots.

### 6.3 Which Meeting Day Loses a Session?

| Day | Sessions lost to holidays |
|---|---|
| Monday | none (only College Week) |
| Tuesday | Dec 8 |
| Wednesday | Mar 10 |
| Thursday | Feb 11, Mar 18, Mar 25 (Holy Week) |
| Friday | Dec 18, Mar 26 (Good Friday), Apr 9 |
| Saturday | Feb 6, Mar 27 |

If a section's only meeting in a week falls on a holiday, move that content to async or merge it into the next meeting.

### 6.4 Pacing Warnings

1. **Midterm is the tightest term:** about 3 weeks (6 meetings) between the Prelim and Midterm exams. Docker, Compose and Redis are taught back to back.
2. **Final build time is thin:** about 2 lab meetings (M15). Mitigations: (a) repo skeleton due at M14, built over Holy Week; (b) run M14 (Tech Stacks deck) self-paced with its built-in quiz; (c) start the MVC refactor right after the Pre-final exam.
3. **Pre-final** gets extra time from College Week, used for the async audit.
4. **Christmas break** sits between Git (M3) and Flask (M4). Assign a small Git practice task due Jan 4 to 9.
5. **M4 is dense** (Flask + SQL + mini project in 3 meetings). If needed, shorten Git or move some Python to pre-reading.

---

## 7. PRELIM — Foundations (M1–M4)

**Goal:** Students write basic Python, use Git, understand why projects are organized the way they are, and build a small Flask CRUD app on XAMPP MySQL.
**Window:** Dec 1 to Jan 12 (7 meetings). **Prelim Exam Jan 13 to 15.**

### M1 — Intro to Software Design + Python Fundamentals I
**Schedule:** Week 1 (Dec 1 to 5), 2 meetings

**Software design basics**
- **Design vs. implementation:** design decides *how the system is structured* (modules, data, interfaces); implementation writes the code that realizes it. Poor design is expensive because it shows up later as bugs and slow changes.
- **Quality attributes:** maintainability (easy to change), readability, testability, performance, reliability, security, scalability. Design is mostly about **trade-offs** between them (e.g., caching speeds reads but risks stale data).
- **Functional vs. non-functional requirements:** what the system does vs. how well it does it (response time, uptime, security).
- **Where design fits in the SDLC:** requirements, design, implementation, testing, deployment, maintenance.

**Python fundamentals I**
- Setup: Python 3.12+, VS Code, running scripts, the REPL.
- Variables and types: `int`, `float`, `str`, `bool`, `None`; f-strings; `input()` and `print()`.
- Operators and expressions; string methods and slicing.
- Control flow: `if/elif/else`, `for`, `while`, `break/continue`, `range()`.
- Functions: `def`, parameters, default and keyword arguments, `return`, scope, docstrings.
- Collections: `list`, `tuple`, `dict`, `set`; iteration; list comprehensions (intro).

**Meeting split:** Meeting 1 = design intro, setup, types, control flow. Meeting 2 = functions, collections, drills.
**Activity:** 10 to 15 short coding drills. Hand out a deliberately messy script (one long file, duplicated code, magic numbers) to revisit in M9.
**Output:** Lab sheet 1.

### M2 — Python II
**Schedule:** Week 2 (Dec 7 to 12), 1 meeting (Dec 8 holiday)

**Key concepts**
- **Classes and objects:** `class`, `__init__`, instance attributes, methods, `__str__`/`__repr__`.
- **Encapsulation by convention:** `_private` naming, `@property` for controlled access.
- **Inheritance vs. composition:** "is-a" vs. "has-a"; prefer composition when unsure. Short intro to `@dataclass`.
- **Modules and packages:** `import`, `from x import y`, `__init__.py`, `if __name__ == "__main__":`. Why we split code into files (one responsibility per module).
- **Virtual environments and dependencies:** `python -m venv .venv`, activating it (Windows: `.venv\\Scripts\\activate`), `pip install`, `pip freeze > requirements.txt`. Why each project gets its own environment.
- **Exceptions and files:** `try/except/finally`, raising errors, `with open(...)`, the `json` module.

**Note:** One meeting only, so run it as demo + lab and push practice to async.
**Output:** Lab sheet 2 (a small OOP program split across modules).

### M3 — Git Basics + Project Structure
**Schedule:** Week 3 (Dec 14 to 18), 1 meeting (Dec 17 Year-End Activity, Dec 18 local holiday)

**Git concepts**
- Working directory, staging area and repository; a commit is a snapshot.
- Core commands: `git init`, `status`, `add`, `commit -m`, `log`, `diff`, `clone`, `push`, `pull`.
- Branching: `branch`, `switch`/`checkout`, `merge`; reading and resolving a simple merge conflict.
- Good commit messages (short imperative summary, one change per commit).
- `.gitignore`: never commit `.venv/`, `__pycache__/`, `.env`, or credentials.
- GitHub: remote repo, README, issues (optional).

**Why we name folders and files the way we do**
- PEP 8 naming: `snake_case` for modules and functions, `PascalCase` for classes.
- Predictable layout lets any developer find things: `app/` (code), `tests/`, `docs/`, `requirements.txt`, `README.md`, `.env.example`.
- `__init__.py` makes a folder a package; `requirements.txt` at the root so tools find it.
- Flask's own defaults are `templates/` and `static/`; names like `models/` and `controllers/` are team conventions. Conventions reduce arguments and onboarding time.

**Break assignment (optional, due Jan 4 to 9):** push the Python exercises to GitHub with at least 5 meaningful commits and a README.
**Output:** GitHub repo link.

### M4 — Flask, MVC Concept, XAMPP CRUD Mini Project
**Schedule:** Weeks 4 to 5 (Jan 4 to 12), 3 meetings (2 + 1)

**Meeting 1 (Jan 4 to 9): Web foundations, Flask and the MVC idea**
- **HTTP basics:** client/server, request and response, methods (GET for reading, POST for sending data), status codes (200 OK, 301/302 redirect, 400, 404, 500); DNS name lookup; HTTPS/TLS at a high level.
- **REST conventions (concept preview):** resource URLs and method semantics (GET, POST, PATCH, DELETE); the server-rendered CRUD project does not require a separate REST API.
- **Flask basics:** `Flask(__name__)`, `@app.route`, `request.form`, `redirect`, `url_for`, `render_template`, running with `flask --app app run --debug` (development only).
- **Jinja2:** `{{ value }}`, `{% for %}`, `{% if %}`, template inheritance (`extends`, `block`), `static/` files.
- **MVC concept (no implementation yet):** *Model* = data and business rules; *View* = what the user sees (Jinja templates); *Controller* = receives the request, calls the model, picks the view (Flask route functions). Why separate them: easier changes, testing and teamwork.
- Preview of the final project folder layout.

**Meeting 2 (Jan 4 to 9): SQL, XAMPP and CRUD**
- **Relational basics:** tables, rows, primary keys, foreign keys; `CREATE TABLE`, `INSERT`, `SELECT ... WHERE`, `UPDATE`, `DELETE`, a simple `JOIN`; brief ACID transaction example for a stock update and sale record.
- **XAMPP:** start MySQL (XAMPP bundles MariaDB, which is MySQL-compatible) and use phpMyAdmin to create the database. Default root with an empty password is for local learning only.
- **PyMySQL from Flask:** connect, create a cursor, run queries, commit.
- **Parameterized queries:** `cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))`. Never build SQL with f-strings. Demo SQL injection to show why.
- Link to M14: XAMPP is the A-M-P of a LAMP stack.

**Meeting 3 (Jan 11 to 12):** Mini-project lab + Prelim review.

**Mini Project:** Flask CRUD app (list, add, edit, delete) on XAMPP MySQL (e.g., student records, inventory, library). Each student picks a topic.
**Deliverables:** GitHub repo + README. **Due at the first meeting of Week 6 (Jan 18 to 23)**, because it becomes the app containerized in M5.
**Prelim Exam (Jan 13 to 15):** Python basics, Git, Flask routes/templates, SQL basics, MVC concept.

---

## 8. MIDTERM — Containers and Caching, No MVC / No ORM (M5–M8)

**Goal:** Students containerize their app and add Redis. Code structure stays *deliberately simple* so its limits become visible later.
**Window:** Jan 18 to Feb 6 (6 meetings). **Midterm Exam Feb 8 to 10.**

### M5 — Docker Fundamentals
**Schedule:** Week 6 (Jan 18 to 23), 2 meetings. The M4 mini project is due at the first meeting.

**Key concepts**
- **Why containers:** same environment everywhere, fixing "works on my machine". A container shares the host kernel (lighter than a VM).
- **Image vs. container:** an image is a read-only template built in layers; a container is a running instance of it. Images come from registries like Docker Hub.
- **Docker Desktop requirements:** virtualization enabled in BIOS, WSL2 on Windows, enough RAM.
- **Dockerfile** for Flask:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
```

- **Layer caching:** copy `requirements.txt` and install *before* copying the code, so dependency layers are reused.
- **gunicorn instead of `flask run`:** the dev server isn't meant for production. The app must bind to `0.0.0.0` inside a container.
- **Port mapping:** `docker run -p 5000:5000 ...` maps host port to container port.
- **Commands:** `build`, `run`, `ps`, `logs`, `exec`, `stop`, `rm`, `images`. Add a `.dockerignore` (`.venv`, `.git`, `__pycache__`, `.env`).
- **Talking to XAMPP from a container:** `localhost` inside a container is the container itself. Until Compose is introduced, use `host.docker.internal` (Docker Desktop) to reach the XAMPP DB.
- Run as a non-root user (brief mention).

**Activity:** Containerize the M4 Flask app and have it talk to XAMPP MySQL.
**Output:** Working Dockerfile.

### M6 — Docker Compose: App + MySQL + Redis
**Schedule:** Week 7 (Jan 25 to 30), 2 meetings

**Key concepts**
- **Compose file** defines multiple services, networks and volumes in one `docker-compose.yml`. Run with `docker compose up --build`; stop with `docker compose down` (`-v` also removes volumes).
- **Service names are hostnames:** the app connects to host `db` or `redis`, not `localhost`.
- **MySQL container:** `image: mysql:8`, with `MYSQL_ROOT_PASSWORD` and `MYSQL_DATABASE` set via environment. A **named volume** on `/var/lib/mysql` keeps data across restarts. SQL files in `/docker-entrypoint-initdb.d/` run on first start.
- **Redis container:** `image: redis:7`, no config needed for learning.
- **Health checks and `depends_on`:** `depends_on` with `condition: service_healthy` makes the app wait for the database (MySQL takes seconds to be ready, so apps may fail on startup without this).
- **Configuration:** environment variables and `.env`; never commit secrets; commit `.env.example` instead.
- **Moving data from XAMPP:** export from phpMyAdmin (or `mysqldump`), then import via an init script.

```yaml
services:
  web:
    build: .
    ports: ["5000:5000"]
    env_file: .env
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
  db:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: ${DB_PASSWORD}
      MYSQL_DATABASE: ${DB_NAME}
    volumes: ["dbdata:/var/lib/mysql"]
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "localhost"]
      interval: 5s
      retries: 10
  redis:
    image: redis:7
volumes:
  dbdata:
```

**Gotchas:** port 3306 conflict with XAMPP (stop XAMPP or map `3307:3306`); CRLF line endings in scripts on Windows (add `.gitattributes`).
**Output:** `docker compose up` runs app + MySQL + Redis.

### M7 — Redis: Caching, Sessions, Rate Limiting
**Schedule:** Week 8 (Feb 1 to 6), first meeting. If you meet on Saturday, Feb 6 is a holiday, so compress with M8.

**Key concepts**
- **What Redis is:** an in-memory key-value store (very fast; data lives in RAM). Data types: strings, hashes, lists, sets, sorted sets.
- **Commands:** `SET`, `GET`, `DEL`, `EXPIRE`, `TTL`, `INCR`, `HSET`/`HGET`. Try them with `redis-cli` in the container.
- **From Flask:** `redis.Redis(host="redis", port=6379, decode_responses=True)`.
- **Use case 1: cache-aside.** Check Redis first; on a miss, query the DB, store the result with a TTL.

```python
def get_student(student_id):
    key = f"student:{student_id}"
    cached = r.get(key)
    if cached:
        return json.loads(cached)
    row = query_db(student_id)          # slow path
    r.set(key, json.dumps(row), ex=60)  # TTL of 60 seconds
    return row
```

- **Cache invalidation:** TTL expiry, or delete the key on update/delete. Trade-off: shorter TTL = fresher data, more DB load.
- **Use case 2: sessions in Redis.** Keeps the app *stateless* so more than one app container can serve the same user (needed later for load balancing).
- **Use case 3: rate limiting (fixed window).**

```python
count = r.incr(f"rate:{ip}")
if count == 1:
    r.expire(f"rate:{ip}", 60)
if count > 100:
    abort(429)
```

- **Caveat:** Redis is not the source of truth. It can lose data unless persistence is configured, so the database stays authoritative.

**Activity:** Add at least one real Redis use case to the app.
**Output:** Redis feature working inside Docker.

### M8 — Midterm Project Demo
**Schedule:** Week 8 second meeting (project work), then the **Midterm Exam window (Feb 8 to 10)** for the written exam and live demo. Fallback if exam slots are full: demos on Feb 12 to 13 (midterm grades are due Feb 17).

**Requirements**
- Flask app with CRUD and raw SQL; structure may stay simple (single `app.py` or flat files).
- Runs from a fresh clone with `docker compose up`.
- Uses MySQL and Redis (Redis with a real purpose).
- README with setup steps; clean Git history.
- A short **"pain points" list**: what felt messy or hard to change. This is reused in the M9 audit.

**Midterm Exam:** Docker, Compose, Redis, SQL.

---

## 9. PRE-FINAL — System Design Applied (M9–M12)

**Goal:** Students analyze their own midterm code, learn design tools, and plan the final project.
**Window:** Feb 12 to Mar 13 (6 meetings). **Pre-final Exam Mar 15 to 17.**

### M9 — Design Principles, SOLID, Code Smells
**Schedule:** Week 9 (Feb 12 to 13), 1 meeting (Feb 11 holiday; Thursday sections lose that day). The audit is done **async during College Week (Feb 15 to 19)**.

**Key concepts**
- **Cohesion and coupling:** aim for high cohesion (a module does one related thing) and low coupling (modules depend on each other as little as possible).
- **Abstraction, modularity, information hiding.**
- **DRY** (don't repeat yourself), **KISS** (keep it simple), **YAGNI** (don't build what you don't need), **separation of concerns**.
- **SOLID with Python examples:**
  - *S* Single Responsibility: a route function shouldn't validate, query SQL and format HTML.
  - *O* Open/Closed: add behavior by extension (e.g., a new payment/export type) without editing old code.
  - *L* Liskov Substitution: subclasses must be usable wherever the parent is.
  - *I* Interface Segregation: small interfaces (`abc.ABC` or `typing.Protocol`) instead of one big one.
  - *D* Dependency Inversion: depend on abstractions; pass dependencies in (e.g., inject the DB or Redis client) instead of creating them inside functions.
- **Code smells:** long functions, "god" files, duplicated code, magic numbers, SQL mixed into routes, primitive obsession, shotgun surgery (one change touches many files).
- **Refactoring basics:** extract function, rename, move function, introduce parameter object, replace magic numbers with constants.

**Activity (async):** **Audit your own midterm code.** Identify at least 5 smells, name the principle each violates, and propose a fix.
**Output:** Audit report (1 to 2 pages).

### M10 — UML and ERD; Design Document
**Schedule:** Week 10 (Feb 22 to 27), 2 meetings

**Key concepts**
- **Use case diagram:** actors, use cases, system boundary; what the system does from the user's view.
- **Class diagram:** classes with attributes and methods; relationships (association, aggregation, composition, inheritance, dependency); multiplicity (1, 0..*, 1..*).
- **Sequence diagram:** lifelines and messages over time. Example: browser sends request to controller, controller calls service, service checks Redis, falls back to the database, then returns a response.
- **Activity diagram:** workflow with decisions and parallel steps.
- **ERD:** entities, attributes, primary/foreign keys; cardinality (1:1, 1:N, M:N). M:N relationships need a junction table.
- **Normalization:** 1NF (atomic values), 2NF (no partial dependencies), 3NF (no transitive dependencies), with a worked example. Explain when denormalizing is acceptable (e.g., read-heavy cache).
- **Tools:** draw.io, PlantUML or Mermaid (diagrams as text can live in Git).
- **Design document outline:** purpose and scope, functional and non-functional requirements, architecture overview, data model (ERD), key sequences, and a list of ADRs.

**Activity:** Draft UML + ERD for the final project idea.
**Output:** Draft design doc.

### M11 — Design Patterns in Python; ORM Concepts
**Schedule:** Week 11 (Mar 1 to 6), 2 meetings

**Design patterns**
- **What a pattern is:** a named, reusable solution to a common problem, with trade-offs. It's a shared vocabulary, not a recipe to force.
- **Python note:** first-class functions, modules and decorators simplify many classic patterns.
- **Creational:** *Factory* (create the right object by type, e.g., report exporters); *Singleton* (and why a module-level object is usually enough in Python); *Builder* (brief).
- **Structural:** *Adapter* (wrap a third-party client behind your own interface); *Facade* (one simple interface over a complicated subsystem); *Decorator* pattern vs. Python's `@decorator` syntax (e.g., a caching decorator).
- **Behavioral:** *Strategy* (swap algorithms, e.g., pricing or sorting rules as functions); *Observer* (notify subscribers when something happens).
- **Application-level:** *Repository* (hide data-access details behind an interface) and *Service layer* (business logic separate from routes and DB code).

**ORM concepts (preview of the final)**
- **What an ORM does:** maps classes to tables, objects to rows, so you work with Python objects instead of raw SQL.
- **SQLAlchemy 2.0 style:** declarative models with `Mapped[...]` and `mapped_column(...)`, queries via `select()` and a `Session`.
- **Relationships:** one-to-many and many-to-many with `relationship()` and `back_populates`.
- **Lazy vs. eager loading and the N+1 problem:** looping over parents and triggering one query per child; fix with eager loading.
- **Migrations:** Alembic / Flask-Migrate (`flask db init`, `migrate`, `upgrade`) to evolve the schema safely and track changes in Git.
- **Trade-offs:** faster development and safer queries vs. hidden SQL and possible performance traps.
- **Read replicas (brief):** an ORM can route reads and writes to different databases; discussed in M12.

**Activity:** Identify 2 to 3 patterns for the final project and where each will be used.
**Output:** Pattern plan added to the design doc.

### M12 — Planning & Scaling Part 1 (deck) + Final Project Proposal
**Schedule:** Week 12 (Mar 8 to 13), 1 meeting (Mar 10 Eid al-Fitr). **Pre-final Exam Mar 15 to 17.**

**Deck topics (M12 deck):** scalability (vertical vs. horizontal), load balancing, caching, database scaling, asynchronous processing and message queues, statelessness and rate limiting, technical debt, versioning, roadmapping, documentation (README, API docs, ADRs, onboarding docs), monitoring and observability, CI/CD, team and process scaling, and when *not* to scale.

**Added guide segments:** latency vs. throughput, P95/P99 response times, and rough workload/worker estimates with assumptions. A video-platform design exercise applies object storage, encoding queues, workers, CDN delivery and consistency trade-offs; interview transcript scale figures are exercise assumptions, not verified platform statistics.

**Instructor adds short segments** (not separate labs) so all eight concepts are covered:
- **Load balancing:** round robin vs. least connections; sticky sessions vs. stateless apps; a quick nginx + 2 app containers demo.
- **Caching layers:** browser, CDN, application (Redis), database; cache-aside and TTL.
- **Replication:** one primary, read replicas; benefit (read scaling, failover) and risk (**replication lag**, stale reads).
- **Sharding:** splitting data by a partition key; hotspots, cross-shard queries, complexity. Usually a last resort.
- **CDN:** edge caches for static assets; why it helps latency and origin load.
- **Monitoring:** logs, metrics and traces; health checks; alerting.
- **Async processing:** queues and workers; retries and idempotency.
- **CAP theorem:** during a network partition, a distributed system must choose between consistency and availability. Connect it to cache staleness and read replicas.
- **Performance and capacity:** distinguish latency from throughput, read P95/P99, and make a rough rate/worker estimate from stated assumptions.
- **Video-platform synthesis exercise:** scope upload and playback, estimate workload, and sketch object storage, metadata, encoding workers/queues, CDN delivery and acceptable consistency. Treat the transcript's traffic figures as assumptions rather than verified statistics.

**Output:** Final project proposal (scope, features, design doc v1) and the Scaling Plan template.
**Pre-final Exam:** design principles, UML/ERD, patterns, scaling concepts.

---

## 10. FINAL — Full-Stack MVC + ORM (M13–M16)

**Goal:** Students deliver a clean, documented, tested full-stack application and defend its design.
**Window:** Mar 22 to Apr 13 (5 meetings). **Final Exam / Defense Apr 14 to 16.**

### M13 — Planning & Scaling Part 2 (deck): Choosing a Stack, Prioritizing
**Schedule:** Week 13 (Mar 22 to 24), 1 meeting (Mar 18 local holiday; Holy Week Mar 25 to 27)

**Deck topics (M13 deck):** choosing a tech stack, common stack layers, SQL vs. NoSQL, a practical decision process, real-life scenarios, and prioritizing features with **RICE** scoring.

**RICE in brief:** score = (Reach × Impact × Confidence) ÷ Effort. Use it to cut the proposal down to a realistic MVP.

**Activity:** Apply RICE to the proposal's feature list; start the Scaling Plan.
**Output:** Prioritized feature list and **Scaling Plan draft** (all 8 concepts, one short paragraph each).

### M14 — Tech Stacks (deck): Compare and Justify
**Schedule:** Week 14 (Mar 29 to Apr 3), first of 2 meetings. Can run self-paced (deck + built-in quiz) to free lab time.

**Deck topics (M14 deck):** what a tech stack is, the core layers, and common stacks (MERN, MEAN, LAMP, LEMP, Django, Rails, JAMstack, Spring Boot, .NET, Python AI, serverless, mobile, DevOps/data, GraphQL), plus how to choose. Add a concise architecture decision guide comparing modular monoliths and microservices, with API gateways and service discovery as supporting concepts.

**Course application:** compare *our* stack (Flask + MySQL + Redis + Docker) with LAMP and one other stack, and write it down as an ADR.

**ADR format (short):** Title, Status, Context, Decision, Consequences.
- **ADR-001:** Why this stack.
- **ADR-002 (pick one):** why SQLAlchemy over raw SQL; why Redis over in-process caching; or Redis/RQ vs. RabbitMQ for background jobs.

**Due at this meeting:** repo skeleton (app factory, MVC folders, Docker files carried over from the midterm), built over Holy Week.

### M15 — Build Lab: MVC + SQLAlchemy + Alembic + Redis + Tests
**Schedule:** Week 14 second meeting + Week 15 (Apr 5 to 10, 1 meeting; Apr 9 holiday). About 2 lab meetings, so most work happens async.

**Key concepts**
- **Application factory:** `create_app()` builds the app from a config, which makes testing and multiple environments easy.

```python
# app/__init__.py
import redis
from flask import Flask
from .config import Config
from .extensions import db, migrate

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    db.init_app(app)
    migrate.init_app(app, db)
    app.extensions["redis"] = redis.Redis.from_url(
        app.config["REDIS_URL"], decode_responses=True)

    from .controllers.items import bp as items_bp
    app.register_blueprint(items_bp)
    return app
```

- **Config from environment:** `Config`, `TestConfig`, `ProdConfig`; secrets from env vars.
- **MVC in Flask:** models (SQLAlchemy classes) = M; blueprints (route handlers) = C; Jinja templates = V; a **service layer** holds business logic and Redis caching.
- **Layering rule:** controllers call services; services use models/repositories; models know nothing about Flask routes.
- **Migrations:** Alembic via Flask-Migrate; commit migration files.
- **Validation and errors:** validate input at the controller, handle 404/500 with error handlers, never show stack traces to users.
- **Monitoring basics:** a `/health` endpoint (checks DB and Redis), structured logging, request timing.
- **Testing:** `pytest`, Flask's test client, fixtures for the app and DB (a separate test database), `fakeredis` or a test Redis for cache tests. Test services and models directly, plus a few route tests.
- **Code quality:** `ruff`/`flake8` and `black`; keep functions short.

**Target structure**
```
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
├── migrations/
├── tests/
├── docs/                  # UML, ERD, ADRs, scaling plan
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

**Output:** Working MVC + ORM app with tests (progress check).

### M16 — Local, VM and Phone Deployment and Final Defense
**Schedule:** Week 16 (Apr 12 to 13), 1 meeting, then **Final Exam / Defense Apr 14 to 16**. Final grades are due Apr 21 and clearance signing runs Apr 5 to 16, so schedule defenses early in the window.

**Fresh-clone deployment and local network test**
- Start the complete final app with `docker compose up --build` from a **fresh clone**; test this before the defense.
- For a private-LAN smoke test, run `flask --app app run --host=0.0.0.0 --port=5000` without `--debug`, or use the Module 16 Dockerfile example with `docker run -p 5000:5000`. `EXPOSE 5000` alone does not publish the container port.
- To test from a phone, use the laptop/VM LAN IP and keep the phone on the same trusted network. In VirtualBox, use a **Bridged Adapter** or configure NAT port forwarding. Open only the app port; keep MySQL and Redis private.
- The Flask built-in server and its Dockerfile example are for controlled classroom LAN checks. Use the Gunicorn-based Compose setup for a public tunnel or production-style run.

**Optional public tunnel**
- If the examiner is off-network or the instructor requires a public URL, expose only the **app port** through a tunnel (never MySQL or Redis):
  - **ngrok:** `ngrok http 5000` (needs an account auth token; check current free-tier limits and URL behavior).
  - **VS Code port forwarding (Dev Tunnels):** forward port 5000 in the Ports panel and set visibility as needed; requires sign-in.
  - **Cloudflare Tunnel:** `cloudflared tunnel --url http://localhost:5000` for a quick temporary URL.
- **Security before network access:** turn **debug mode off**, set a real `SECRET_KEY`, change default passwords, don't commit `.env`, and stop the app and any temporary network route after the defense.

**Defense format (suggested):** 10 min demo, 5 min architecture walkthrough, 10 min individual Q&A on design decisions, patterns and trade-offs (for example: "why is this logic in the service layer?" and "what happens if Redis goes down?").

---

## 11. Final Project Requirements (Checklist)

**Technical**
- [ ] Starts from a fresh `git clone` with `docker compose up`
- [ ] Flask application with **MVC** structure and an application factory
- [ ] **ORM** (SQLAlchemy) with migrations
- [ ] Relational database in a container (MySQL, or Postgres if you prefer)
- [ ] **Redis** used for a real purpose
- [ ] At least **3 of the 8 concepts implemented**: caching, monitoring, plus rate limiting or async
- [ ] At least 2 design patterns, with justification
- [ ] `pytest` suite with meaningful tests
- [ ] Reachable from a phone or second VM during the defense over a trusted LAN or tunnel; use Gunicorn for public tunnel access

**Documentation**
- [ ] README (setup, run, architecture overview)
- [ ] UML (class + sequence) and ERD
- [ ] At least 2 ADRs
- [ ] **Scaling Plan covering all 8 concepts** (applies / doesn't apply, and why)
- [ ] Prioritized feature list (RICE)

**Process**
- [ ] Clean Git history showing individual contributions

## 12. Pre-Defense Checklist and Gotchas

| Issue | What to do |
|---|---|
| Port 3306 conflict (XAMPP vs. MySQL container) | Stop XAMPP, or map the container to 3307 |
| Docker Desktop is heavy | Needs virtualization on in BIOS and enough RAM. Plan a fallback (lab PCs or pairing) |
| CRLF line endings in scripts | Add `.gitattributes`; convert to LF |
| App starts before the DB is ready | Use a DB health check and `depends_on` with `service_healthy` |
| Using `localhost` between containers | Use Compose service names |
| `flask run` or debug mode in the demo | Use gunicorn; debug off, especially behind a tunnel |
| Laptop sleeps during demo | Plug in, disable sleep, test beforehand |
| Tunnel URL changes or is blocked on school Wi-Fi | Test early; keep a backup tunnel option |
| Secrets committed to Git | Use `.env`, `.gitignore`, and commit only `.env.example` |

## 13. Assessment Plan (draft, adjust to school policy)

| Component | Weight |
|---|---|
| Quizzes and lab exercises (including the M12 to M14 deck quizzes) | 20% |
| Term exams (Prelim, Midterm, Pre-final, Final) | 30% |
| Term projects (mini project, midterm project, design docs, Scaling Plan) | 20% |
| Final project (system + documentation) | 20% |
| Defense and individual contribution (Git history) | 10% |

### Final Project Rubric (draft)

| Criteria | Weight |
|---|---|
| Architecture and code structure (MVC, layering, patterns) | 25% |
| Working system (Docker, DB, Redis, ORM) | 20% |
| Design documentation (UML, ERD, ADRs, README, Scaling Plan) | 20% |
| Testing and code quality | 15% |
| Defense and Q&A | 20% |

## 14. Recommended References

- *Architecture Patterns with Python* (Percival & Gregory), free online
- *Head First Design Patterns* (concepts)
- refactoring.guru (patterns with Python examples)
- Flask, SQLAlchemy, Alembic, Docker and Redis official documentation
- Sommerville, *Software Engineering*
- Instructor decks: M12 (Planning & Scaling Part 1), M13 (Part 2), M14 (Tech Stacks)

## 15. Open Items to Confirm

1. Confirm the course runs in the **2nd semester, AY 2026-2027** (Dec 1 to Apr 16).
2. Confirm the **units and lecture/lab split** for your section, since that changes how much build time you have.
3. Confirm that "no ORM / no MVC" applies to the **midterm** project.
4. Confirm calendar assumptions: no classes during the Christmas break and College Week, and how Dec 17 is handled.
5. Share your **meeting day(s)** so the holiday-hit table (6.3) can be finalized per section.
6. Decide how to protect final-term build time: self-paced M14, repo skeleton at M14, or both.
7. Confirm whether midterm demos happen inside the exam window (Feb 8 to 10) or on Feb 12 to 13.
8. Confirm the final database: MySQL (continuity with XAMPP) or Postgres.
9. Confirm group size for projects (individual, pairs or groups of 3).
10. Decide on a fallback for students whose laptops can't run Docker Desktop.
