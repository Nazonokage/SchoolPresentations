# Module 8 — Midterm Project Demo

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 8 of 16 (Midterm term) |
| Calendar window | Week 8 (Feb 1 to 6), second meeting for project work. Then the **Midterm Exam window (Feb 8 to 10)** for the written exam and live demo |
| Fallback | If exam slots are full, demos may happen on **Feb 12 to 13** (midterm grades are due Feb 17). Your instructor will announce which applies |
| Meetings | 1 project-work meeting of about 3 hours, followed by the exam-window demo |
| Meeting split | **First 30 minutes:** requirements and demo format. **Next 2 hours:** hands-on fresh-clone test, rehearsal, and pain points. **Last 30 minutes:** questions and exam review |
| Estimated study time | About 3 hours in class + 4 to 6 hours after class (polish, rehearsal, exam review) |
| Tools needed | Docker Desktop, Git, a browser, a terminal, your project from Modules 4 to 7 |
| Focus of this module | **Verifying and presenting what you built.** No new technology: you prove that it works on a clean machine, and you honestly describe what is hard about the code |

### Learning Objectives

By the end of this module, you will be able to:

1. **Verify** that your project starts from a fresh `git clone` with a single `docker compose up`.
2. **Demonstrate** CRUD, a Redis cache, and your extra Redis feature in a short, rehearsed demo.
3. **Explain** how your app, MySQL and Redis communicate, using the correct terms (service name, volume, TTL, parameterized query).
4. **Write** a clear README and keep a clean Git history that shows your own work.
5. **Identify** at least five concrete "pain points" in your code and say why each makes change harder.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Flask CRUD with raw, parameterized SQL | Module 4 |
| Dockerfile, `gunicorn`, port mapping | Module 5 |
| Compose, service names, volumes, health checks, `.env.example` | Module 6 |
| Redis cache-aside with TTL, invalidation, sessions or a rate limiter | Module 7 |
| Git commits, `.gitignore`, README | Module 3 |

### What You Will Produce

Your **midterm project**: a Flask CRUD app with **raw SQL**, MySQL and Redis in Docker Compose, running from a fresh clone. It comes with a README, a clean Git history, and a short **"pain points" list**. The list is reused in Module 9, when you audit your own code.

---

## B. Main Lesson

### B1. Midterm Project Requirements

| # | Requirement | How it is checked |
|---|---|---|
| 1 | Flask app with **CRUD** and **raw SQL** (parameterized) | Live demo: add, list, search, edit, delete |
| 2 | Structure may stay **simple** (a single `app.py` or a few flat files) | Code review |
| 3 | Runs from a **fresh clone** with `docker compose up` | You (or the instructor) clone and run it |
| 4 | Uses **MySQL** and **Redis**, and Redis has a **real purpose** | Demo of cache hit/miss, sessions or rate limit |
| 5 | **README** with setup steps | A classmate can follow it |
| 6 | **Clean Git history** | `git log --oneline` shows steady, meaningful commits |
| 7 | **"Pain points" list** | Submitted and discussed |

**What is deliberately *not* allowed (yet):** no MVC structure and no ORM in this project. Keeping the code simple on purpose is how the problems become visible. In the final term you will redesign this same project using MVC, SQLAlchemy and patterns, and you will point at your own midterm code to explain what each change fixes.

> **Design lens:** a good engineer can say, "this is simple, and here is exactly where it will hurt when the project grows." That sentence is the core of the pain points list.

**Common mistake:** adding extra frameworks or restructuring the whole project in the last week, "to make it better." Anything that is new and untested is a demo risk. Polish and verify what already works.

### B2. The System You Are Demonstrating

```mermaid
flowchart LR
    U[Browser] -->|"localhost:5000"| W
    subgraph Docker Compose network
        W[web<br/>Flask + gunicorn] -->|"db:3306 (SQL)"| D[(db<br/>MySQL, volume dbdata)]
        W -->|"redis:6379"| R[(redis<br/>cache, sessions, counters)]
    end
```

Be ready to explain each arrow in your own words:

- The browser reaches only the **web** service (the only published port).
- The web service talks to MySQL by the **service name** `db`, and to Redis by `redis`.
- MySQL data lives in a **named volume**, so it survives `docker compose down`.
- Redis is **not** the source of truth: it speeds things up, and the database holds the real data.

### B3. The Fresh-Clone Test

"It works on my machine" is exactly the problem Docker is supposed to solve. The **fresh-clone test** proves it:

1. Clone your repository into a **new folder**.
2. Create `.env` from `.env.example`.
3. Run `docker compose up --build`.
4. Open the app and use every feature.

If any step needs something that is not written in your README, the test has found a bug in your **documentation or setup**, and that is what the test is for.

A few things to check before the test:

| Check | Why |
|---|---|
| `git status` shows nothing uncommitted | Otherwise your clone is missing your latest work |
| Everything is **pushed** (`git push`) | The clone comes from GitHub, not from your folder |
| `.env` is **not** in the repository, `.env.example` is | Secrets stay private; teammates still know the settings |
| `docker compose down -v` was run before the test | Proves the database initializes itself from `schema.sql` |

**Common mistake:** testing in your original folder. It contains files that Git does not track (such as `.env` and old volumes) that hide missing pieces.

### B4. The Demo: Format and Script

Plan about **7 minutes** of demo and **3 to 5 minutes** of questions. Practice with a timer.

| Time | What to show | What to say |
|---|---|---|
| 0:00 to 0:45 | The repo on GitHub: README, folder list, commit history | "This is the project, and these are the steps to run it." |
| 0:45 to 2:00 | Fresh start: `docker compose down -v`, then `docker compose up --build` (have images already downloaded) | "Three services: web, db, redis. The app waits for the database health check." |
| 2:00 to 4:00 | CRUD: add an item, search, edit, delete | "Queries use `%s` parameters, so user input is never glued into SQL." |
| 4:00 to 5:30 | Redis: `/api/items/1` shows `MISS`, then `HIT`; edit the item and show `MISS` again | "The TTL is 60 seconds. I delete the key on update so users never see old data." |
| 5:30 to 6:30 | Your second Redis feature (session persists after `docker compose restart web`, or the rate limiter returns 429) | "This keeps the app stateless / protects it from floods." |
| 6:30 to 7:00 | Your top three pain points | "These are the three things that will be hardest to change, and why." |

**Prepare a backup:** keep a short screen recording or a set of screenshots of the working app, in case the network or Docker misbehaves. Mention it only if needed.

**Typical questions you should be ready for:**

- Why does the app connect to `db` and not `localhost`?
- What happens to the data when you run `docker compose down`? And `down -v`?
- What is the TTL and why did you choose it?
- What happens if Redis stops? Is any data lost?
- Why do you use `%s` placeholders instead of an f-string in SQL?
- Why does the app use `gunicorn` and not `flask run`?

### B5. The Pain Points List

A **pain point** is a specific place in your code that is **hard to read, change, test, or trust**. This is not a list of bugs; the app works. It is a list of **design weaknesses**.

A good pain point has **evidence** and a **consequence**:

| Weak | Strong |
|---|---|
| "My code is messy." | "The database connection code is copied into five routes in `app.py`. Changing the host means editing five places." |
| "It is hard to test." | "Validation, SQL and HTML rendering are in one function, so I can only test it by clicking in the browser." |

Use this table (a filled-in example from the instructor's Sari-Sari project):

| # | Pain point | Evidence | Why it hurts |
|---|---|---|---|
| 1 | Connection code repeated in every route | `get_connection()` plus `try/finally` in 5 routes | A change to connection handling touches many places |
| 2 | Validation, SQL and HTML rendering mixed in routes | `add_item()` is about 25 lines doing all three | Cannot test one part alone |
| 3 | Cache keys and invalidation scattered | `item:{id}` appears in 3 functions | Easy to forget one place and serve stale data |
| 4 | Magic numbers | `10` (low stock), `60` (TTL), `100` (rate limit) typed in several places | A rule change means searching the whole file |
| 5 | Raw SQL strings inside `app.py` | 8 SQL strings in route functions | Renaming a column means editing many strings by hand |
| 6 | No automated tests | Only manual clicking | A change can break something silently |
| 7 | Schema changes require deleting data | Init script runs only on an empty volume (`down -v`) | No safe way to evolve the database |

In Module 9 you will name each pain point with a proper term (code smell, principle violated), and in Modules 11 and 15 you will fix them with patterns, an ORM, migrations and tests. For now, **write them in your own words**.

**Common mistake:** writing "no problems found." Every project has pain points. You are graded on how honestly and specifically you see them.

### B6. README and Git History

A README is the front door of your project. A good midterm README has:

1. **Title and one-line description**
2. **Prerequisites** (Docker Desktop, Git)
3. **Setup**: clone, copy `.env.example` to `.env`, edit values
4. **Run**: `docker compose up --build`, then the URL
5. **Stop and reset**: `docker compose down`, and `down -v` to wipe data
6. **Features**: the CRUD pages, the Redis features, and the routes
7. **Architecture**: a small diagram or three sentences (web, db, redis)
8. **Pain points** (or a link to the file)

For Git history, check with:

```powershell
git log --oneline
```

You should see **many small commits** with clear messages written over several days, not one giant commit on the last night. History is part of how your individual contribution is judged.

### B7. Midterm Exam Coverage

The written **Midterm Exam** covers **Docker, Compose, Redis and SQL**. Use this table to check yourself:

| Topic | You should be able to |
|---|---|
| **Docker** | Explain image vs. container; read and explain every Dockerfile line; explain layer caching, `-p HOST:CONTAINER`, `0.0.0.0`, `.dockerignore`, `host.docker.internal`; use `build`, `run`, `ps`, `logs`, `exec`, `stop`, `rm` |
| **Compose** | Write a service; explain service names as hostnames; explain volumes, `down` vs. `down -v`, init scripts, health checks and `depends_on`; explain `.env` and `.env.example` |
| **Redis** | Use `SET`/`GET`/`DEL`/`EXPIRE`/`TTL`/`INCR`; trace a cache hit and miss; explain TTL trade-offs, invalidation, sessions, a fixed-window limiter, and why Redis is not the source of truth |
| **SQL** | Write `SELECT ... WHERE`, `INSERT`, `UPDATE`, `DELETE`, a `JOIN`; explain primary and foreign keys; explain parameterized queries and SQL injection |

Expect a mix of **reading code or output**, **fixing a broken file**, and **short design questions** ("why did you choose this?"). The review quiz in Section F is practice for this.

### B8. Eight System Design Concepts Thread

After Module 7, here is where you stand:

| Concept | Status in your midterm project |
|---|---|
| Caching | **Implemented** (Redis cache-aside with TTL) |
| Rate limiting | **Implemented** if you chose Option B in Module 7 |
| Sessions in Redis | **Implemented** if you chose Option A (prepares for load balancing) |
| Monitoring | Coming in Module 15 (`/health`, structured logs, request timing) |
| Async processing | Optional stretch (Module 15) |
| Load balancing | Instructor demo (Module 12) |
| Replication, sharding, CDN, CAP | Analysis only, written into your **Scaling Plan** (Modules 12 and 13) |

No new concept is introduced in this module. If you are curious what each one needs from your code, look at the pain points list: most of them are the reasons a bigger system would struggle.

---

## C. Analogies and Use Cases

### Analogies

**1. The fresh-clone test is cooking from scratch in someone else's kitchen.**
Your dish tastes great at home, where the tools and spices are already in place. A real test is cooking it in a stranger's kitchen with only the recipe card (README). If the recipe leaves out "add salt," you find out immediately.
*Design lesson: documentation and setup are part of the product.*

**2. A pain points list is the checklist a mechanic writes after inspecting a jeepney.**
The jeepney still runs, but the mechanic notes: worn brake pads, loose seat bolts, an old belt. None of it is an emergency today, and all of it is cheaper to fix before a long trip than after a breakdown.
*Design lesson: knowing exactly where a working system is fragile is a skill, not an embarrassment.*

**3. The demo rehearsal is a pre-flight checklist.**
Pilots do not trust memory. They run the same list before every flight, even when nothing has ever gone wrong. You rehearse for the same reason: to catch the failure that only shows up when someone is watching.
*Design lesson: repeatable checks beat confidence.*

### Use Cases

**1. Handing a project to a client.** A freelance team delivers an online store. The client's developer clones the repository on a new laptop, follows the README, and must get a running site. If the README is incomplete, the client loses trust, even if the code is excellent.
*Design lesson: reproducibility is a delivery requirement.*

**2. A release-readiness review at a ride-hailing startup.** Before a release, the team lists known weaknesses (duplicated code, missing tests, a fragile migration step) and ranks them. They do not fix everything now, but everyone knows what the risks are.
*Design lesson: knowing technical debt is the first step to managing it.*

**3. A school portal demo to the principal.** A demo fails on a slow Wi-Fi connection because images had to be downloaded live. The team learns to pull images and warm up the system beforehand.
*Design lesson: remove unnecessary risk from anything you cannot afford to fail in front of an audience.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- The midterm project is deliberately **simple**: raw SQL, no MVC, no ORM, so its limits become visible.
- A **fresh-clone test** is the proof that your project is reproducible.
- Commit and **push** everything; run the test from a new folder with a copied `.env`.
- Rehearse a **7-minute demo** with a script and a backup plan.
- A good **pain point** names a specific place, the evidence, and why it hurts.
- Keep a **clean Git history** of many small, clear commits.
- The Midterm Exam covers **Docker, Compose, Redis and SQL**.

### FAQs

**1. Can I add MVC or an ORM to impress the instructor?**
No. The midterm project must stay simple on purpose. In the final project, you will refactor it to MVC and an ORM, and your pain points list is what shows you understand *why*.

**2. What if my laptop cannot run Docker Desktop well?**
Tell your instructor **now**, not on demo day. A fallback (such as using a lab PC or pairing with a classmate) must be arranged ahead of time.

**3. What if `docker compose up` is slow or fails during the demo?**
Pull images ahead of time (`docker compose pull` and one earlier full `up --build`), keep the project open and warmed up, and have your backup screenshots or recording ready. Stay calm and describe what you would check (`docker compose ps`, `docker compose logs`).

**4. Will I lose marks for having many pain points?**
No. A long, specific list is a sign of understanding. Marks are lost for a vague list, or for claiming there are none.

**5. Should the demo use XAMPP?**
No. The project must run entirely in Docker Compose, with the MySQL container. XAMPP was only for Module 4.

**Next up:** In **Module 9** you will give each of your pain points a proper name, such as code smells and SOLID principles, and write an audit report.

---

## E. Guided Drills / Code Projects

> **This module is checklist-based.** The drills are rehearsals: concrete steps, each with a pass or fail result.

### Lab Session Plan

| Time | Activity | Where |
|---|---|---|
| 0:00 to 0:30 | Requirements, demo format, Q&A | In class |
| 0:30 to 1:30 | **Drill 1:** fresh-clone test and fixes | In class (lab) |
| 1:30 to 2:30 | **Drill 2:** timed demo rehearsal with a partner | In class (lab) |
| 2:30 to 3:00 | **Drill 3 start:** pain points list; exam review questions | In class (lab) |
| After class | Finish Drill 3, README polish, tag your final commit, exam review | After class / async |

**Lab PC tips:** if you use a lab PC for the demo, pull your images there **before** your slot, because first-time image downloads need internet and time. Keep your project on a flash drive or cloud folder, and never leave real passwords on a shared PC.

### Drill 1 (Guided): The Fresh-Clone Test

**Step 1.** In your original project folder, check that everything is committed and pushed.

```powershell
git status
git log --oneline
git push
```

```text
On branch main
nothing to commit, working tree clean
```

If `git status` lists changes, commit them first.

**Step 2.** Confirm that secrets are not tracked. Neither command should print `.env` itself (`.env.example` is expected).

```powershell
git ls-files | Select-String ".env"
```

```bash
git ls-files | grep ".env"
```

```text
.env.example
```

**Step 3.** Stop your current containers and clear old data in the original folder.

```powershell
docker compose down -v
```

**Step 4.** Clone into a new folder next to your project. Use your **own** repository URL, which you can copy from the green **Code** button on GitHub.

```powershell
cd ..
git clone <your-repository-url> midterm-fresh-test
cd midterm-fresh-test
```

**Step 5.** Create `.env` from the template and fill in your own values.

```powershell
Copy-Item .env.example .env
notepad .env
```

```bash
cp .env.example .env
```

**Step 6.** Start everything, with no other setup.

```powershell
docker compose up --build
```

**Step 7.** In a second terminal, check the services.

```powershell
docker compose ps
```

```text
NAME                       SERVICE   STATUS                    PORTS
midterm-fresh-test-db-1    db        Up 45 seconds (healthy)   3306/tcp, 33060/tcp
midterm-fresh-test-redis-1 redis     Up 45 seconds             6379/tcp
midterm-fresh-test-web-1   web       Up 30 seconds             0.0.0.0:5000->5000/tcp
```

(Names depend on the folder name; your table may show more columns.)

**Step 8.** Use the app at `http://localhost:5000` and tick each box:

- [ ] The list page shows the sample data from `schema.sql`.
- [ ] Add, edit and delete all work.
- [ ] Search works, including a search for text like `' OR '1'='1` (it must return nothing, not crash or show everything).
- [ ] `curl.exe -i http://localhost:5000/api/items/1` shows `X-Cache: MISS`, then `HIT`.
- [ ] Your second Redis feature works (session survives `docker compose restart web`, or the rate limiter returns `429`).

**Step 9.** Write down **everything that did not work or was not in the README**, fix it in your original project, commit, push, and repeat the test. Stop when the whole test passes with no surprises.

**Step 10.** Clean up the test folder.

```powershell
docker compose down -v
cd ..
```

### Drill 2 (Semi-Guided): Timed Demo Rehearsal

**Goal:** deliver the 7-minute script from section B4 smoothly, twice.

1. Pair up with a classmate. One presents; the other keeps time and a **checklist of the six demo steps**.
2. **Run 1:** present using the script. The partner writes down every place you hesitated, said "uh," or searched for a command.
3. **Run 2:** present again after fixing those spots (for example, keep commands in a text file ready to paste).
4. **Failure drills.** The partner picks one at random and you must **diagnose it out loud** using `docker compose ps` and `docker compose logs`:
   - Stop Redis (`docker compose stop redis`): what still works?
   - Change `DB_HOST` in the Compose file to `localhost`: what error appears?
   - Run `docker compose down -v`, then `up`: what does the data look like?
5. Swap roles.

**Fill in this table after rehearsal (your own answers):**

| Question | Your answer in one sentence |
|---|---|
| What happens to the data on `down`? On `down -v`? | |
| What happens if Redis stops? | |
| Why `db` and not `localhost`? | |
| Why parameterized queries? | |
| Why `gunicorn` and not `flask run`? | |

### Drill 3 (Challenge): Pain Points List and Final Polish

**Requirements.** Write your pain points list and finish your repository.

**Acceptance criteria:**

- A file `PAIN_POINTS.md` in the repository with **at least 5 pain points**, each with a **specific location** (file and function), **evidence**, and **why it hurts**, using the table format from section B5.
- At least **one** pain point is about **testing**, one about **repeated code**, and one about **where code lives** (what is mixed together).
- README contains all eight items from section B6, and a classmate has confirmed they could run the project from it.
- `git log --oneline` shows **at least 15 commits** over several days, with clear messages.
- You have created a **tag** on your final demo version (see below).
- No `.env`, passwords or `.venv/` are in the repository.

**Tag your demo version.** A tag is a permanent label on a commit, so everyone knows exactly which version you are presenting:

```powershell
git tag -a midterm-demo -m "Midterm demo version"
git push origin midterm-demo
```

**README template (copy and fill in):**

~~~markdown
# Sari-Sari Inventory Tracker (Midterm)

A Flask CRUD app with MySQL and Redis, running in Docker Compose.

## Prerequisites
- Docker Desktop, Git

## Setup
1. Clone: `git clone <repository-url>`
2. Copy `.env.example` to `.env` and replace every `change_me` value.

## Run
`docker compose up --build`, then open http://localhost:5000

## Stop and reset
- Stop: `docker compose down` (data is kept)
- Wipe data: `docker compose down -v`

## Features
- Items: list, search, add, edit, delete
- Redis: cache-aside for `/api/items/<id>` (TTL 60 s), <your second feature>

## Architecture
web (Flask + gunicorn) -> db (MySQL, volume) and redis (cache)

## Pain points
See PAIN_POINTS.md
~~~

### Pre-Demo Checklist

Use this the day before and one hour before your demo.

| When | Check | Done |
|---|---|---|
| Day before | Fresh-clone test passes (Drill 1) | [ ] |
| Day before | Tag `midterm-demo` is pushed | [ ] |
| Day before | `docker compose pull` and a full `up --build` were run on the demo computer | [ ] |
| Day before | Backup screenshots or a short screen recording saved | [ ] |
| Day before | Laptop charger packed; sleep and screen lock set to never while plugged in | [ ] |
| 1 hour before | Docker Desktop is running; no old containers using ports 5000 or 3306 (`docker ps`) | [ ] |
| 1 hour before | Internet or hotspot tested; GitHub opens | [ ] |
| 1 hour before | Demo commands saved in a text file for pasting | [ ] |
| 1 hour before | `PAIN_POINTS.md` and the README open in tabs | [ ] |
| Before you start | Browser zoom large enough to read from the back of the room | [ ] |

### Graded Deliverable: Midterm Project

| Item | Details |
|---|---|
| Output | **Midterm project** |
| Contents | Repository with the Flask app, `Dockerfile`, `docker-compose.yml`, `schema.sql`, `.env.example`, `.gitignore`, `.dockerignore`, `.gitattributes`, README, `PAIN_POINTS.md`, and the `midterm-demo` tag |
| Due | At your **live demo** during the Midterm Exam window (Feb 8 to 10), or on **Feb 12 to 13** if your instructor uses the fallback. Do not push new feature code after your demo slot starts |
| Submission | Repository URL on the learning platform, plus a live demo |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Runs from a fresh clone with `docker compose up` | 25 | Works after copying `.env.example`, with no undocumented steps |
| CRUD with raw, parameterized SQL | 15 | All operations work; every query uses `%s` parameters; input is validated |
| Docker and Compose configuration | 15 | Services, volume, health check, service names and `.env` used correctly |
| Redis with a real purpose | 15 | Cache-aside with TTL and invalidation, plus a second feature, or one feature explained very well |
| README and Git history | 10 | Complete README; at least 15 clear commits; no secrets |
| Demo and Q&A | 10 | Within time; confident answers on service names, volumes and TTL |
| Pain points list | 10 | At least 5 specific, honest items with evidence and consequences |

### Troubleshooting (Demo-Day Failures)

| Symptom | Likely cause | Fix |
|---|---|---|
| `docker compose up` is very slow or stuck pulling images | First-time download on slow Wi-Fi | Pull images **before** the demo: `docker compose pull`; use a mobile hotspot if needed |
| `error during connect` or `Cannot connect to the Docker daemon` | Docker Desktop is not running | Start Docker Desktop and wait until it is ready |
| `Bind for 0.0.0.0:5000 failed: port is already allocated` | An old container is using port 5000 | `docker ps`, then `docker stop <name>` |
| `Bind for 0.0.0.0:3306 failed` | XAMPP or another database uses 3306 and your Compose file publishes it | Remove the `ports:` entry for `db` (it is not needed), or stop XAMPP MySQL |
| `The "DB_PASSWORD" variable is not set` | `.env` missing after a fresh clone | `Copy-Item .env.example .env` and fill in the values |
| `OperationalError (1045) Access denied` | Old volume has a different password | `docker compose down -v`, then `up --build` |
| App shows empty tables | Volume already existed, so `schema.sql` did not run | `docker compose down -v`, then `up --build` |
| Web logs show Redis `ConnectionError` | `REDIS_HOST` is `localhost` or not set | Set `REDIS_HOST: redis` for the web service; rebuild |
| Page works on your laptop but not in the clone | A file exists only on your computer (untracked or ignored) | Compare `git status --ignored`; add the missing file or document the step |
| Everything returns 429 during the demo | Rate limit set to the low test value | Reset `RATE_LIMIT` to a normal value in `.env`; delete the `rate:` key |
| Laptop goes to sleep mid-demo | Power settings | Plug in the charger, disable sleep, and test beforehand |

### Stretch Goal (optional)

Record a **3-minute screen recording** of the whole demo and save it outside the repository (not in Git). If anything fails live, you can show the recording while you explain what you would investigate. Add the `docker compose logs` command you used most to your README under "Troubleshooting."

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It also works as midterm exam practice for Docker, Compose, Redis and SQL.

**Question 1.** Look at this query, then pick what it returns from the `items` and `categories` tables.

```sql
SELECT c.name, COUNT(*) AS total
FROM items i JOIN categories c ON c.id = i.category_id
GROUP BY c.name;
```

- A. Every item name with its price
- B. The number of categories
- C. All categories, even those with no items, with a count of 0
- D. The number of items in each category

**Correct Answer: D**
`JOIN` connects each item to its category, and `GROUP BY` counts items per category. C is wrong because an inner `JOIN` drops categories that have no items.

---

**Question 2.** After you edit `app.py` and rebuild the image, which step is **cached** by Docker, given this Dockerfile?

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
```

- A. Only `FROM`
- B. `COPY . .`
- C. `FROM`, `WORKDIR`, `COPY requirements.txt` and `RUN pip install`, because `requirements.txt` did not change
- D. Nothing, because any change invalidates every layer

**Correct Answer: C**
Docker reuses layers until it reaches the first one whose inputs changed, which is `COPY . .`. D describes what would happen if the code were copied **before** installing dependencies.

---

**Question 3.** In Compose, why does the Flask service use `DB_HOST=db`?

- A. Because `db` is the MySQL root user's name
- B. Because Compose creates a hostname for each service name on the shared network
- C. Because `localhost` is forbidden in Docker
- D. Because MySQL only accepts connections from hosts named `db`

**Correct Answer: B**
Service names resolve as hostnames inside the Compose network. C is false: `localhost` is allowed, but inside the web container it points to the web container itself.

---

**Question 4.** You run `docker compose down -v` and then `docker compose up`. What is different from running `down` and `up`?

- A. The database starts empty and `schema.sql` runs again
- B. Redis keeps its keys
- C. The images are downloaded again
- D. Nothing, because `-v` means "verbose"

**Correct Answer: A**
`-v` removes the named volumes, so MySQL initializes from scratch. D is the common misunderstanding: in this command `-v` means "volumes."

---

**Question 5.** (Design reasoning) Your cache TTL is 300 seconds. Users complain that after an admin changes a price, customers still see the old price for minutes. What is the **best** improvement?

- A. Remove Redis completely
- B. Increase the TTL to 3600 seconds
- C. Delete the item's cache key whenever the item is updated, and keep the TTL as a safety net
- D. Disable the database

**Correct Answer: C**
Delete-on-write fixes freshness without losing the benefits of caching. B makes staleness worse, and A gives up the speed-up when a small change would solve the problem.

---

**Question 6.** (Short scenario) A classmate says: "My project runs perfectly, so my pain points list can just say 'none'." How do you respond, and what would you ask them to look for?

**Model Answer:** Working code can still be hard to change, test or trust. Ask them to look for repeated code (such as connection handling in several routes), functions that do several jobs (validation, SQL and rendering together), magic numbers, cache keys scattered in different places, and the lack of tests. Each of these has evidence in the code and a consequence when the project grows.

---

**Question 7.** (Short scenario) During your demo, `docker compose up` shows the web container restarting repeatedly, and the browser shows nothing. Describe the first three things you check, in order.

**Model Answer:** (1) `docker compose ps`, to see which service is unhealthy or restarting. (2) `docker compose logs web` (and `db`), to read the actual error message, for example `OperationalError 2003` (wrong host or database not ready) or `1045` (password mismatch with the existing volume). (3) Check `.env` and the Compose `environment:` values for the failing setting, fix it, and if the error is a stale password or empty tables, run `docker compose down -v` and start again.

---

**Question 8.** Which statement about SQL injection is correct?

- A. Parameterized queries (`%s` with a tuple) send user input as data, so it cannot change the meaning of the query
- B. Using an f-string is safe if the input is checked in the browser
- C. SQL injection is only possible with the `DELETE` statement
- D. Redis caching prevents SQL injection

**Correct Answer: A**
The database treats parameters as values, never as SQL commands. B is wrong because browser checks can be bypassed.
