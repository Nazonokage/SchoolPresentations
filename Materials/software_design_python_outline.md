# Software Design (Python / Flask) — Semester Outline

**Program:** BS Computer Engineering (BSCpE)
**Course:** Software Design (check exact title, code and units against your school's approved curriculum / current CMO)
**Language / Framework:** Python 3, Flask
**Format:** 16 modules across 4 terms (Prelim, Midterm, Pre-final, Final)
**Calendar:** Aligned to the Interface Computer College (Iloilo) Collegiate Calendar, **Second Semester AY 2026-2027** (Dec 1, 2026 to Apr 16, 2027)
**Status:** DRAFT for instructor review

---

## 1. Course Description (draft)

This course introduces students to the principles and practice of designing software systems. Using Python and Flask, students move from basic scripting and version control, to a containerized web application with a database and cache, and finally to a cleanly structured full-stack application using the MVC architecture and an ORM. Design is taught by contrast: students first build a deliberately simple application, audit it against design principles, and then refactor it into a well-architected system.

## 2. Course Outcomes (draft, to be mapped to your program outcomes)

By the end of the course, students should be able to:

1. **Apply** Python fundamentals and Git to build and manage a small software project.
2. **Explain** and **apply** software design principles (cohesion, coupling, SOLID, DRY, KISS).
3. **Model** a system using UML and ERD diagrams.
4. **Apply** common design patterns and the MVC architecture in a Python web application.
5. **Build** a containerized application using Docker and Docker Compose with a database and Redis.
6. **Evaluate** technology stacks and scaling concerns, and justify decisions in writing (ADRs).
7. **Deliver** a documented, tested, full-stack project and defend its design.

## 3. Teaching Approach: "Build, Feel the Pain, Refactor"

| Term | Stack | Deliberately NOT yet |
|---|---|---|
| Prelim | Python, Git, Flask + XAMPP (MySQL), MVC as a *concept* | Docker, Redis, ORM |
| Midterm | Flask + MySQL + Docker + Redis, raw SQL | MVC structure, ORM |
| Pre-final | System design applied; audit of midterm code | New major features |
| Final | Flask + MVC + ORM + Docker + Redis, run on student laptop | — |

The final project is effectively a **redesign of the midterm project**. Students should be able to point at specific problems in their midterm code and explain how MVC, the ORM and the patterns fix them.

> **Assumption to confirm:** "No ORM" and "no MVC" apply to the midterm project; ORM and full MVC are required only in the final.

## 4. Schedule Overview (Calendar-Aligned)

**Assumptions (please confirm, see Section 13):**
- The course runs in the **2nd semester, AY 2026-2027** (Dec 1, 2026 to Apr 16, 2027), since the 1st semester ended Nov 11.
- **2 meetings per week normally; 1 meeting in holiday weeks.** A "meeting" is about 3 hours (one lecture block).
- The Christmas break (Dec 19 to Jan 3) and College Week (Feb 15 to 19) are treated as **no regular class**. The calendar shows no school days for the break, and College Week is listed as Sports & Cultural Activities. Dec 17 (Year-End Activity) is treated as a possibly lighter or suspended day.
- Exam weeks follow the calendar exactly, and the written exam takes one meeting slot.

### 4.1 Key Dates

| Event | Date |
|---|---|
| Start of Second Semester | Dec 1, 2026 |
| Christmas break (no school days listed) | Dec 19, 2026 to Jan 3, 2027 |
| Resumption of classes | Jan 4, 2027 |
| **Preliminary Exam** | **Jan 13 to 15** |
| **Midterm Exam** | **Feb 8 to 10** |
| College Week (Sports & Cultural) | Feb 15 to 19 |
| **Pre-Final Exam** | **Mar 15 to 17** |
| Holy Week holidays | Mar 25 to 27 |
| Clearance signing period | Apr 5 to 16 |
| **Final Exam** | **Apr 14 to 16** |
| End of School Year | Apr 16 |

**Grade submission deadlines:** Prelim Jan 20, Midterm Feb 17, Pre-final Mar 24, Final Apr 21.

### 4.2 Week-by-Week Plan

| Term | Wk | Dates | Meetings | Module / Focus | Calendar notes |
|---|---|---|---|---|---|
| **Prelim** | 1 | Dec 1 to 5 | 2 | **M1** Intro + Python I | Start of semester (Dec 1) |
| | 2 | Dec 7 to 12 | 1 | **M2** Python II | Dec 8 holiday |
| | 3 | Dec 14 to 18 | 1 | **M3** Git + project structure | Dec 17 Year-End Activity; Dec 18 local holiday |
| | break | Dec 19 to Jan 3 | 0 | Optional Git practice | Christmas break |
| | 4 | Jan 4 to 9 | 2 | **M4** Flask + MVC concept; SQL + XAMPP CRUD | Classes resume Jan 4 |
| | 5 | Jan 11 to 12 | 1 | **M4** Mini-project lab + Prelim review | |
| | exam | Jan 13 to 15 | exam | **Prelim Exam** | |
| **Midterm** | 6 | Jan 18 to 23 | 2 | **M5** Docker fundamentals | Mini project due |
| | 7 | Jan 25 to 30 | 2 | **M6** Compose: App + MySQL + Redis | |
| | 8 | Feb 1 to 6 | 2 | **M7** Redis; **M8** project work | Feb 6 (Sat) Chinese New Year |
| | exam | Feb 8 to 10 | exam | **Midterm Exam** + project demo | |
| **Pre-final** | 9 | Feb 12 to 13 | 1 | **M9** Principles, SOLID, smells | Feb 11 holiday |
| | CW | Feb 15 to 19 | 0 | Async: audit own midterm code | College Week |
| | 10 | Feb 22 to 27 | 2 | **M10** UML + ERD + design doc | |
| | 11 | Mar 1 to 6 | 2 | **M11** Patterns + ORM concepts | |
| | 12 | Mar 8 to 13 | 1 | **M12** Planning & Scaling Pt 1 + proposal | Mar 10 Eid al-Fitr |
| | exam | Mar 15 to 17 | exam | **Pre-final Exam** | Mar 18 local holiday |
| **Final** | 13 | Mar 22 to 24 | 1 | **M13** Planning & Scaling Pt 2, RICE | Holy Week starts Mar 25 |
| | HW | Mar 25 to 27 | 0 | Async: start repo skeleton | Holy Week |
| | 14 | Mar 29 to Apr 3 | 2 | **M14** Tech Stacks + ADRs; **M15** build lab | |
| | 15 | Apr 5 to 10 | 1 | **M15** Build lab (continued) | Apr 9 Araw ng Kagitingan |
| | 16 | Apr 12 to 13 | 1 | **M16** Deployment + defense prep | |
| | exam | Apr 14 to 16 | exam | **Final Exam / Project Defense** | End of school year Apr 16 |

**Total:** about 24 regular meetings plus 4 exam slots.

### 4.3 Which Meeting Day Loses a Session?

Depending on your meeting day, a holiday may remove a session. Weeks marked "1 meeting" above already assume this.

| Day | Sessions lost to holidays |
|---|---|
| Tuesday | Dec 8 |
| Wednesday | Mar 10 |
| Thursday | Feb 11, Mar 18, Mar 25 (Holy Week) |
| Friday | Dec 18, Mar 26 (Good Friday), Apr 9 |
| Saturday | Feb 6, Mar 27 |
| Monday | none (only College Week) |

If a section's only meeting in a week falls on a holiday, move that content to async or merge it into the next meeting.

### 4.4 Pacing Warnings

1. **Midterm is the tightest term:** only about 3 weeks (6 meetings) between the Prelim and Midterm exams. Docker, Compose and Redis must be taught back to back.
2. **Final build time is thin:** only about 2 meetings of lab (M15). Mitigations: (a) require a repo skeleton at M13 (Mar 22 to 24), built over Holy Week; (b) run M14 (Tech Stacks deck) as self-paced with its built-in quiz and use that meeting for lab; (c) start the MVC refactor right after the Pre-final exam.
3. **Pre-final** gets its extra time from College Week. Use it for the async audit of the midterm code.
4. **Christmas break** sits between Git (M3) and Flask (M4). Assign a small Git practice task due on Jan 4 to 9 so students stay warm.

---

## 5. PRELIM — Foundations (M1–M4)

**Goal:** Students can write basic Python, use Git, understand why projects are organized the way they are, and build a small Flask CRUD app on XAMPP MySQL.
**Window:** Dec 1 to Jan 12 (7 meetings), **Prelim Exam Jan 13 to 15**.

### M1 — Intro to Software Design + Python Fundamentals I
**Schedule:** Week 1 (Dec 1 to 5), 2 meetings
**Topics**
- What is software design? Design vs. implementation; why design matters
- Quality attributes: maintainability, readability, testability, performance
- Python setup: Python 3, VS Code, running scripts, REPL
- Data types, variables, operators, strings
- Control flow: `if`, `for`, `while`
- Functions: parameters, return values, scope
- Lists, tuples, dicts, sets

**Meeting split:** Meeting 1 = intro, setup, types, control flow. Meeting 2 = functions, collections, drills.
**Activities:** Short coding drills (10 to 15 exercises); a "messy script" example to be revisited in M9.
**Output:** Lab sheet 1.

### M2 — Python II
**Schedule:** Week 2 (Dec 7 to 12), 1 meeting (Dec 8 holiday)
**Topics**
- OOP basics: classes, objects, methods, `__init__`, `__str__`
- Modules and packages; `import`; why we split code into files
- Virtual environments (`venv`), `pip`, `requirements.txt`
- File I/O, exceptions (`try/except`)

**Note:** One meeting only, so run it as demo + lab and push practice to async.
**Output:** Lab sheet 2.

### M3 — Git Basics + Project Structure
**Schedule:** Week 3 (Dec 14 to 18), 1 meeting (Dec 17 Year-End Activity, Dec 18 local holiday)
**Topics**
- **Git basics:** `init`, `add`, `commit`, `status`, `log`, branches, merge, `.gitignore`
- GitHub: remote repos, `push`/`pull`, README
- **Why we name folders and files the way we do:** naming conventions, `snake_case`, package structure, `__init__.py`, `tests/`, `docs/`

**Break assignment (optional, due first meeting after Jan 4):** push the Python exercises to GitHub with at least 5 meaningful commits and a README.
**Output:** GitHub repo link.

### M4 — Flask, MVC Concept, XAMPP CRUD Mini Project
**Schedule:** Weeks 4 to 5 (Jan 4 to 12), 3 meetings (2 + 1)
**Topics**
- *Meeting 1 (Jan 4 to 9):* HTTP basics (request/response, GET/POST, status codes); Flask app, routes, `request`, redirects; Jinja2 templates, template inheritance, `static/`; forms and basic validation. **MVC introduced as a concept only:** Model, View, Controller roles; why separation helps. Flask's defaults are `templates/` and `static/`; MVC folder names (`models/`, `controllers/`) are *our* convention. Preview of the final project folder layout.
- *Meeting 2 (Jan 4 to 9):* Relational basics (tables, keys, `SELECT/INSERT/UPDATE/DELETE`); starting XAMPP (MySQL + phpMyAdmin; Apache not required); connecting Flask to MySQL with PyMySQL (raw SQL); parameterized queries (avoid SQL injection); link to M14: XAMPP is the A-M-P of a LAMP stack.
- *Meeting 3 (Jan 11 to 12):* Mini-project lab + Prelim review.

**Mini Project:** Flask CRUD app (list, add, edit, delete) on XAMPP MySQL, such as student records, inventory or library. Each student picks a topic.
**Deliverables:** GitHub repo + README. **Due at the first meeting of Week 6 (Jan 18 to 23)**, since it becomes the app students containerize in M5.
**Prelim Exam (Jan 13 to 15):** Python basics, Git, Flask routes/templates, SQL basics, MVC concept.

> **Pacing note:** M4 packs Flask, SQL and a mini project into 3 meetings. If it feels too heavy, shorten Git (M3) or move part of Python I to async pre-reading.

---

## 6. MIDTERM — Containers and Caching, No MVC / No ORM (M5–M8)

**Goal:** Students containerize their app and add Redis. The code structure is *deliberately simple* so that its limits become visible later.

### M5 — Docker Fundamentals
**Schedule:** Week 6 (Jan 18 to 23), 2 meetings. The M4 mini project is due at the first meeting and becomes the app to containerize.
**Topics**
- Why containers? "Works on my machine" problem
- Image vs. container; registries
- Docker Desktop requirements (virtualization, WSL2, RAM)
- Writing a `Dockerfile` for Flask
- Running Flask with **gunicorn** (not `flask run`) in a container
- Common commands: `build`, `run`, `ps`, `logs`, `exec`, `stop`, `rm`
- `.dockerignore`

**Activities:** Containerize the M4 app's Flask part.
**Output:** Working Dockerfile.

### M6 — Docker Compose: App + MySQL + Redis
**Schedule:** Week 7 (Jan 25 to 30), 2 meetings
**Topics**
- `docker-compose.yml`: services, networks, volumes, ports
- MySQL container; persistence with volumes
- Environment variables and `.env` (never commit secrets); `.env.example`
- Service-to-service networking (use service names, not `localhost`)
- Health checks, `depends_on`
- Moving data from XAMPP to the MySQL container (SQL dump / import)
- **Gotcha:** port 3306 conflict with XAMPP, so stop XAMPP or map to 3307
- **Gotcha:** CRLF line endings, so add `.gitattributes`

**Activities:** `docker compose up` runs app + MySQL + Redis.
**Output:** Working compose file.

### M7 — Redis: Caching, Sessions, Rate Limiting
**Schedule:** Week 8 (Feb 1 to 6), first meeting (if you meet on Saturday, Feb 6 is a holiday, so compress with M8)
**Topics**
- What Redis is: in-memory key-value store
- Basic commands: `SET`, `GET`, `EXPIRE`, `INCR`, hashes
- Using `redis-py` from Flask
- **Use case 1:** Cache expensive/frequent queries with TTL
- **Use case 2:** Server-side sessions
- **Use case 3:** Simple rate limiting (counter + expiry)
- Cache invalidation basics

**Activities:** Add at least one real Redis use case to the app.
**Output:** Redis feature working inside Docker.

### M8 — Midterm Project Demo
**Schedule:** Week 8 second meeting (project work) + **Midterm Exam window Feb 8 to 10** (written exam and live demo). Fallback if exam slots are full: demos on Feb 12 to 13 (midterm grades are due Feb 17).
**Requirements**
- Flask app with CRUD and raw SQL
- Runs from a fresh clone with `docker compose up`
- Uses MySQL and Redis (real purpose, not decoration)
- README with setup steps
- Clean Git history

**Note:** Structure may be simple (single `app.py` or flat files). Students should keep a short "pain points" list: what felt messy or hard to change.
**Midterm Exam:** Docker, Compose, Redis, SQL.

---

## 7. PRE-FINAL — System Design Applied (M9–M12)

**Goal:** Students analyze their own midterm code, learn design tools, and plan the final project.

### M9 — Design Principles, SOLID, Code Smells
**Schedule:** Week 9 (Feb 12 to 13), 1 meeting (Feb 11 holiday; Thursday sections lose their Feb 11 session). The audit is done **async during College Week (Feb 15 to 19)**.
**Topics**
- Cohesion and coupling; abstraction; modularity
- DRY, KISS, YAGNI
- SOLID with Python examples (`abc`, duck typing)
- Code smells: long functions, god files, duplicated code, magic numbers, mixed concerns
- Refactoring basics

**Activity:** **Audit your own midterm code.** Identify at least 5 smells and which principles they violate.
**Output:** Audit report (1 to 2 pages).

### M10 — UML and ERD; Design Document
**Schedule:** Week 10 (Feb 22 to 27), 2 meetings
**Topics**
- Use case diagram, class diagram, sequence diagram, activity diagram
- ERD: entities, relationships, keys, normalization (1NF to 3NF)
- Tools: draw.io, PlantUML or Mermaid
- Writing a short design document: purpose, requirements, architecture, data model

**Activity:** Draft UML + ERD for the final project idea.
**Output:** Draft design doc.

### M11 — Design Patterns in Python; ORM Concepts
**Schedule:** Week 11 (Mar 1 to 6), 2 meetings
**Topics**
- Why patterns? Common vocabulary, not recipes to force
- Creational: Factory, Singleton (and when not to use it), Builder
- Structural: Adapter, Facade, Decorator (vs. Python decorators)
- Behavioral: Strategy, Observer
- **Repository / Service layer** idea
- ORM concepts: mapping classes to tables, sessions, relationships, lazy vs. eager loading, migrations
- Preview of SQLAlchemy + Alembic

**Activity:** Identify which 2 to 3 patterns will appear in the final project and where.
**Output:** Pattern plan added to the design doc.

### M12 — Planning & Scaling Part 1 (deck) + Final Project Proposal
**Schedule:** Week 12 (Mar 8 to 13), 1 meeting (Mar 10 Eid al-Fitr). **Pre-final Exam Mar 15 to 17.**
**Deck topics** (from *M12 Planning & Scaling Part 1*)
- Vertical vs. horizontal scaling; load balancing
- Caching, database scaling
- Async processing and message queues
- Statelessness and rate limiting
- Technical debt, versioning, roadmapping
- Documentation: README, API docs, **ADRs**, onboarding docs
- Monitoring/observability, CI/CD
- Team and process scaling; feature flags
- When to scale vs. avoiding premature optimization

**Tie-ins to the course:** Redis caching and rate limiting (M7), ADRs for the final project.
**Output:** Final project proposal (scope, features, design doc v1).
**Pre-final Exam:** Design principles, UML/ERD, patterns, scaling concepts.

---

## 8. FINAL — Full-Stack MVC + ORM (M13–M16)

**Goal:** Students deliver a clean, documented, tested full-stack application and defend its design.

### M13 — Planning & Scaling Part 2 (deck): Choosing a Stack, Prioritizing
**Schedule:** Week 13 (Mar 22 to 24), 1 meeting (Mar 18 local holiday; Holy Week Mar 25 to 27). **Suggested:** students submit a repo skeleton (app factory, MVC folders, Docker files carried over from the midterm) at this meeting, built over Holy Week.
**Deck topics** (from *M13 Planning & Scaling Part 2*)
- Choosing a tech stack; common stack layers; SQL vs. NoSQL
- A practical decision process
- Real-life scenarios and analogies
- Choosing and prioritizing features; **RICE scoring**
- Planning and scaling checklist

**Activity:** Use RICE to cut the proposal down to a realistic MVP.
**Output:** Prioritized feature list.

### M14 — Tech Stacks (deck): Compare and Justify
**Schedule:** Week 14 (Mar 29 to Apr 3), first of 2 meetings. Can be run self-paced (deck + built-in quiz) to free time for the build.
**Deck topics** (from *M14 Tech Stacks*)
- What a tech stack is; the core layers
- MERN, MEAN, LAMP, LEMP, Django, Rails, JAMstack, Spring Boot, .NET, Python AI, serverless, mobile, DevOps/data, GraphQL
- Stack comparison; how to choose

**Activity:** Compare *your* Flask + MySQL/Redis + Docker stack to LAMP and one other stack.
**Output:** **ADR-001: Why this stack.** At least one more ADR (e.g., ORM choice or caching strategy).

### M15 — Build Lab: MVC + SQLAlchemy + Alembic + Redis + Tests
**Schedule:** Week 14 second meeting + Week 15 (Apr 5 to 10, 1 meeting; Apr 9 holiday). About 2 lab meetings, so most work happens async.
**Topics**
- Flask **application factory** (`create_app`), configs (dev/test/prod)
- Blueprints as controllers
- Models with **SQLAlchemy**; relationships
- **Alembic / Flask-Migrate** for schema migrations
- Service layer for business logic and Redis caching
- Input validation and error handling
- Testing with `pytest` (unit + a few integration tests)
- Linting/formatting (`ruff`/`flake8`, `black`)

**Target structure**
```
project/
├── app/
│   ├── __init__.py        # create_app()
│   ├── config.py
│   ├── extensions.py      # db, redis client
│   ├── models/            # M: SQLAlchemy models
│   ├── controllers/       # C: Flask blueprints
│   ├── templates/         # V: Jinja (Flask's default name)
│   ├── services/          # business logic, Redis caching
│   └── static/
├── migrations/
├── tests/
├── docs/                  # UML, ERD, ADRs
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```
**Layering rule:** controllers call services; services use models; models know nothing about Flask routes.
**Output:** Working MVC + ORM app with tests (progress check).

### M16 — Laptop Deployment and Final Defense
**Schedule:** Week 16 (Apr 12 to 13), 1 meeting, then **Final Exam / Defense Apr 14 to 16**. Final grades are due Apr 21; clearance signing runs Apr 5 to 16, so schedule defenses early in the window.
**Topics**
- Exposing the app from a laptop with a tunnel: **ngrok**, **VS Code port forwarding (Dev Tunnels)**, or **Cloudflare Tunnel** (check current free-tier terms)
- Expose only the app port; never MySQL or Redis
- Pre-defense checklist (see Section 10)
- Final defense: demo, architecture walkthrough, Q&A

**Final Exam / Defense:** Individual questions on design decisions, patterns and trade-offs.

---

## 9. Final Project Requirements (Checklist)

**Technical**
- [ ] Starts from a fresh `git clone` with `docker compose up`
- [ ] Flask application using **MVC** structure
- [ ] **ORM** (SQLAlchemy) with migrations
- [ ] A relational database in a container (MySQL, or Postgres if you prefer)
- [ ] **Redis** used for a real purpose (caching, sessions, rate limiting or queue)
- [ ] Application factory, config from environment variables
- [ ] At least 2 design patterns, with justification
- [ ] `pytest` test suite with meaningful tests
- [ ] Reachable via tunnel during the defense

**Documentation**
- [ ] README (setup, run, architecture overview)
- [ ] UML (class + sequence) and ERD
- [ ] At least 2 ADRs
- [ ] Prioritized feature list (RICE)

**Process**
- [ ] Clean Git history showing individual contributions

## 10. Pre-Defense Checklist and Gotchas

| Issue | What to do |
|---|---|
| Port 3306 conflict (XAMPP vs. MySQL container) | Stop XAMPP, or map the container to 3307 |
| Docker Desktop is heavy | Needs virtualization on in BIOS and decent RAM. Plan a fallback (lab PCs or pairing) |
| CRLF line endings in scripts | Add `.gitattributes`; convert to LF |
| Laptop sleeps during demo | Plug in, disable sleep, test beforehand |
| Tunnel URL changes or is blocked on school Wi-Fi | Test early; keep a backup tunnel option |
| Secrets committed to Git | Use `.env`, `.gitignore`, and commit only `.env.example` |
| `flask run` in the container | Use gunicorn; add a `/health` endpoint |
| Using `localhost` between containers | Use compose service names |

## 11. Assessment Plan (draft, adjust to school policy)

| Component | Weight |
|---|---|
| Quizzes and lab exercises (including deck quizzes from M12 to M14) | 20% |
| Term exams (Prelim, Midterm, Pre-final, Final) | 30% |
| Term projects (Mini project, Midterm project, Design docs) | 20% |
| Final project (system + documentation) | 20% |
| Defense and individual contribution (Git history) | 10% |

### Final Project Rubric (draft)

| Criteria | Weight |
|---|---|
| Architecture and code structure (MVC, layering, patterns) | 25% |
| Working system (Docker, DB, Redis, ORM) | 20% |
| Design documentation (UML, ERD, ADRs, README) | 20% |
| Testing and code quality | 15% |
| Defense and Q&A | 20% |

## 12. Recommended References

- *Architecture Patterns with Python* (Percival & Gregory), free online
- *Head First Design Patterns* (concepts)
- refactoring.guru (patterns with Python examples)
- Flask, SQLAlchemy, Alembic, Docker and Redis official documentation
- Sommerville, *Software Engineering*
- Instructor decks: M12 (Planning & Scaling Part 1), M13 (Part 2), M14 (Tech Stacks)

## 13. Open Items to Confirm

1. Confirm the course runs in the **2nd semester, AY 2026-2027** (Dec 1 to Apr 16).
2. Confirm that "no ORM / no MVC" applies to the **midterm** project, as assumed above.
3. Confirm the course code, units and lecture/lab split, and the CMO to map outcomes against.
4. Confirm calendar assumptions: no classes during the Christmas break (Dec 19 to Jan 3) and College Week (Feb 15 to 19), and how Dec 17 (Year-End Activity) is handled.
5. Share your **meeting day(s)** so the holiday-hit table (4.3) can be finalized per section.
6. Decide how to protect build time in the final term: self-paced M14, repo skeleton at M13, or both.
7. Confirm whether midterm demos happen inside the exam window (Feb 8 to 10) or on Feb 12 to 13.
8. Confirm the final database: MySQL (continuity with XAMPP) or Postgres.
9. Confirm group size for projects (individual vs. pairs vs. 3).
10. Decide on a fallback for students whose laptops can't run Docker Desktop.
