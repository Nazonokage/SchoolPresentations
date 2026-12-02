# Module 6 — Docker Compose: App + MySQL + Redis

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 6 of 16 (Midterm term) |
| Calendar window | Week 7, Jan 25 to 30 |
| Meetings | 2 meetings of about 3 hours each |
| Meeting split | **Meeting 1:** Compose basics, MySQL and Redis containers, service names, volumes. **Meeting 2:** health checks, configuration with `.env`, moving data from XAMPP, fresh-clone test |
| Estimated study time | About 6 hours in class + 3 hours after class |
| Tools needed | Docker Desktop (with `docker compose` v2), VS Code, Git, your Module 5 project |
| Images assumed | `mysql:8` and `redis:7` |
| Focus of this module | **Applying commands in the computer lab.** You write one file and run the whole system with one command |

### Learning Objectives

By the end of this module, you will be able to:

1. **Write** a `docker-compose.yml` that defines a web app, a MySQL database and Redis as separate services.
2. **Explain** why services reach each other by **service name** (`db`, `redis`) and not by `localhost`.
3. **Persist** database data with a **named volume** and initialize it with an SQL script.
4. **Configure** the system with `.env` and `.env.example` so that no secret is committed to Git.
5. **Debug** startup problems using health checks, `depends_on`, `docker compose logs` and `docker compose ps`.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Image vs. container, Dockerfile, `build` / `run` / `logs` / `exec` | Module 5 |
| `localhost` inside a container is the container itself | Module 5 |
| App settings read with `os.environ.get(...)` | Modules 4 and 5 |
| `.gitignore`, never committing secrets | Module 3 |
| `schema.sql` and the `categories` / `items` tables | Module 4 |

### What You Will Produce

A **working Compose setup**: `docker compose up` starts your Flask app, a MySQL container and a Redis container, with a persistent database volume, a health check, and configuration in `.env` (with `.env.example` committed). **Redis is started but not yet used by the app.** You will give it a real job in Module 7.

---

## B. Main Lesson

### B1. Why Docker Compose?

In Module 5 you started **one** container with a long `docker run` command and relied on XAMPP for the database. Real applications have several parts, and typing a separate command for each is slow and error-prone.

**Docker Compose** lets you describe **all services, networks and volumes** in one file, `docker-compose.yml`, and start or stop everything with a single command. It also makes your project **reproducible**: anyone can clone your repository and run it.

| | **`docker run` (Module 5)** | **Docker Compose (now)** |
|---|---|---|
| Containers | One at a time | The whole system together |
| Settings | Long command line | Saved in a file in Git |
| Database | XAMPP on your computer | A MySQL container |
| Repeatable by a classmate? | Only if they copy your commands | Yes: `docker compose up` |

**Common mistake:** thinking Compose is a different tool from Docker. It uses the same images and containers; it only gives you a better way to describe and launch them. Use the modern command `docker compose` (with a space), not the old `docker-compose`.

### B2. Anatomy of a Compose File

Compose files use **YAML**, a format where **indentation shows structure** (use spaces, never tabs). Here is the file you will build in this module:

```yaml
services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      DB_HOST: db
      DB_NAME: ${DB_NAME}
      DB_USER: ${DB_USER}
      DB_PASSWORD: ${DB_PASSWORD}
      SECRET_KEY: ${SECRET_KEY}
      REDIS_HOST: redis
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
      - ./schema.sql:/docker-entrypoint-initdb.d/schema.sql:ro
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

| Key | Meaning |
|---|---|
| `services:` | The list of containers that make up your system |
| `build: .` | Build the image from the Dockerfile in this folder (your Module 5 Dockerfile) |
| `image: mysql:8` | Download and use a ready-made image instead of building one |
| `ports: ["5000:5000"]` | Publish a container port on your computer (`HOST:CONTAINER`) |
| `environment:` | Set environment variables inside the container |
| `${DB_NAME}` | Take the value from your `.env` file (section B7) |
| `volumes:` | Attach storage (section B4) |
| `depends_on:` | Control start order (section B6) |

> **No `version:` line.** Older tutorials start with `version: "3"`. Modern Compose ignores it and prints a warning that it is obsolete, so leave it out.

**Common mistakes:**

- Using **tabs** for indentation, or inconsistent spaces. YAML fails with an error such as `mapping values are not allowed here`.
- Forgetting the quotes in `"5000:5000"`. They are recommended so YAML never misreads the colon.

### B3. Service Names Are Hostnames

Compose puts all services on a **private network**. On this network, **each service name works as a hostname**.

```mermaid
flowchart LR
    B[Browser on your PC] -- "localhost:5000" --> W
    subgraph Compose network
        W[web<br/>Flask + gunicorn] -- "host: db, port 3306" --> D[(db<br/>MySQL)]
        W -- "host: redis, port 6379" --> R[(redis<br/>Redis)]
    end
```

- Your Flask app connects with `DB_HOST=db` and `REDIS_HOST=redis`.
- Inside the network, use the **container's** port (`3306`, `6379`). You do **not** need to publish those ports to your computer.
- Only `web` publishes a port, because **only the browser needs to reach it**. Keeping the database off the public side is both simpler and safer.

> **Design lens:** this is **information hiding at the network level**. The database is reachable only by the services that need it. Publishing a port is a deliberate decision, not a default.

**Common mistake:** keeping `DB_HOST=localhost` out of habit. Inside the `web` container, `localhost` is the web container, so the connection fails with error `2003`. The host must be `db`.

### B4. The MySQL Container

| Setting | Purpose |
|---|---|
| `image: mysql:8` | The official MySQL 8 image |
| `MYSQL_ROOT_PASSWORD` | Required: the password for the `root` user |
| `MYSQL_DATABASE` | A database that is created on first start |
| `MYSQL_USER` / `MYSQL_PASSWORD` | A normal user, with full rights on `MYSQL_DATABASE`. Your app uses this user, not `root` |
| `dbdata:/var/lib/mysql` | A **named volume** that stores the database files |
| `./schema.sql:/docker-entrypoint-initdb.d/schema.sql:ro` | A **bind mount** of your SQL script. The image runs scripts in this folder **only the first time** the data directory is empty. `:ro` means read-only |

**Why a volume?** A container's own storage is **deleted with the container**. A **named volume** is managed by Docker and survives `docker compose down` and restarts. Without it, your data would vanish every time you recreate the container.

| Command | Effect on data |
|---|---|
| `docker compose down` | Removes containers and the network. **The volume stays.** |
| `docker compose down -v` | Also **deletes the volumes**, so the database starts empty (and `schema.sql` runs again) |
| `docker compose up` after `down` | Reuses the existing volume |

> **Important consequence:** the init script runs **only once**. If you change `schema.sql` or the passwords in `.env` after the database has been created, nothing changes until you run `docker compose down -v` (which also deletes your data).

**Keep the database name consistent.** Your `schema.sql` from Module 4 contains `USE sari_sari;`. Set `DB_NAME=sari_sari` in `.env` so they match.

**Common mistake:** `MYSQL_USER: root`. The image refuses it, because `root` is created separately with `MYSQL_ROOT_PASSWORD`.

### B5. The Redis Container

```yaml
  redis:
    image: redis:7
```

That is the whole service. Redis needs no configuration for learning. You can check that it is alive:

```powershell
docker compose exec redis redis-cli ping
```

```text
PONG
```

In this module, your app does **not** use Redis yet. We start it now so that Module 7 only needs Python code.

### B6. Health Checks and `depends_on`

MySQL takes several seconds to start the first time. If Flask starts first and tries to connect, it fails with error `2003`. `depends_on` alone only waits until the container has **started**, not until the database is **ready**.

A **health check** is a command Compose runs repeatedly inside the container to ask, "Are you ready?"

```yaml
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "127.0.0.1", "--silent"]
      interval: 5s       # how often to check
      timeout: 5s        # how long one check may take
      retries: 12        # failures allowed before "unhealthy"
      start_period: 20s  # grace time at startup
```

Then the web service waits for it:

```yaml
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
```

| Condition | Waits until |
|---|---|
| `service_started` | The container has started |
| `service_healthy` | The health check passes |

**Why `127.0.0.1` and not `localhost`?** On first start, the MySQL image runs a temporary server that listens only on a local socket while it runs your init scripts. Asking over the network address `127.0.0.1` makes sure the health check passes only when the **real** server is ready.

**Common mistake:** adding `depends_on` without a health check and expecting the app to wait for the database. Always pair `condition: service_healthy` with a `healthcheck`.

> **Design lens:** even with a health check, a robust application **retries** its database connection. Start-up order is a convenience, not a guarantee.

### B7. Configuration: `.env`, `.env.example` and Secrets

Compose reads a file named **`.env`** in the project folder and fills in the `${...}` placeholders in `docker-compose.yml`.

`.env` (real values, **never committed**):

```text
DB_NAME=sari_sari
DB_USER=tindahan
DB_PASSWORD=pick_a_long_password_1
DB_ROOT_PASSWORD=pick_a_different_password_2
SECRET_KEY=pick_a_random_string_3
```

`.env.example` (**committed**, with fake values and no real secrets):

```text
DB_NAME=sari_sari
DB_USER=tindahan
DB_PASSWORD=change_me
DB_ROOT_PASSWORD=change_me_too
SECRET_KEY=change_me_again
```

Add `.env` to `.gitignore` (you did this in Module 3) and to `.dockerignore` (Module 5). A classmate who clones your repository copies `.env.example` to `.env` and fills in their own values.

**Two ways to pass variables into a container:**

| Way | What happens | When to use |
|---|---|---|
| `environment:` with `${...}` | You list **exactly** the variables each service gets | Best default: each service gets only what it needs |
| `env_file: .env` | Every variable in `.env` is passed in | Quick, but gives every container every secret |

We use `environment:` for `web` so that it receives the app password but **not** the database `root` password. That is **least privilege**: give each part only what it needs.

> **Warning:** `docker compose config` prints your file with all values filled in, **including passwords**. Do not paste its output into chats or screenshots.

### B8. Essential Compose Commands

| Command | What it does |
|---|---|
| `docker compose up --build` | Build images if needed and start everything (stays in the terminal) |
| `docker compose up -d` | Start in the background |
| `docker compose ps` | Show the status of each service (look for `healthy`) |
| `docker compose logs -f web` | Follow the logs of one service |
| `docker compose exec db mysql -u tindahan -p sari_sari` | Open a MySQL prompt inside the `db` container (it asks for the password) |
| `docker compose exec redis redis-cli` | Open the Redis command line |
| `docker compose down` | Stop and remove containers and the network (**volumes stay**) |
| `docker compose down -v` | Same, **and delete volumes** |
| `docker compose config` | Check the file for mistakes and show the final version |

### B9. Moving Your Data from XAMPP

Your real data currently lives in XAMPP. To bring it into the MySQL container:

1. Open phpMyAdmin, select the `sari_sari` database, and use **Export** (the **Quick** method, SQL format). It downloads a `.sql` file.
2. Copy that file into your project folder and use it as `schema.sql` (or add it as a second file in `docker-entrypoint-initdb.d`; files run in alphabetical order).
3. Keep the database name consistent with `DB_NAME`.
4. Run `docker compose down -v`, then `docker compose up --build` so the script runs on a fresh volume.

Command-line alternative: `mysqldump -u root sari_sari > schema.sql` using the `mysqldump` program found in XAMPP's `mysql\bin` folder.

> A real data export includes `CREATE TABLE` and `INSERT` statements, so it replaces the sample data. Check that the file is saved as plain text (UTF-8) and opens without strange characters.

**Common mistake:** editing `schema.sql` and expecting the change to appear. The script only runs when the volume is empty: use `down -v`.

### B10. Gotchas Checklist

| Gotcha | What to do |
|---|---|
| **Port 3306 conflict with XAMPP** | You do not need to publish the database port at all. If you want a desktop MySQL tool to connect, publish it as `"3307:3306"` (host port 3307) or stop XAMPP's MySQL |
| **CRLF line endings** | Windows editors may save files with `CRLF`. Scripts that run inside Linux containers can fail with strange errors. Add a `.gitattributes` file (below) |
| **`localhost` between containers** | Use service names: `db`, `redis` |
| **App starts before DB is ready** | Health check plus `depends_on: condition: service_healthy` |
| **Old `version:` key in tutorials** | Remove it |
| **Changed `.env` passwords, but the DB still uses the old ones** | The user was created when the volume was first built. Run `docker compose down -v` |

`.gitattributes` (in the project root):

```text
* text=auto
*.sql text eol=lf
*.sh text eol=lf
```

### B11. Eight System Design Concepts Thread

None of the eight is implemented in this module, but you are laying groundwork:

- **Replication and sharding (Modules 11 and 12, analysis):** you now have a database as a **separate service**, which is the first step to thinking about copies and partitions of data.
- **Load balancing (Module 12, demo):** Compose can start several copies of `web`. That needs Redis-backed sessions (Module 7).
- **Monitoring:** `docker compose ps` (health) and `docker compose logs` are your first monitoring tools.

---

## C. Analogies and Use Cases

### Analogies

**1. Compose is a seating plan for a handaan (feast).**
Instead of telling each guest where to sit one by one, you hand over one plan: who sits where, who needs a serving spoon, who sits next to whom. Everyone arrives, and the party starts from one instruction.
*Design lesson: describe the whole system in one file instead of remembering many commands.*

**2. A health check is waiting for the rice to actually cook before serving the ulam.**
Switching on the rice cooker (`started`) does not mean the rice is ready (`healthy`). If you serve too early, the meal fails. A good cook checks, waits and then serves.
*Design lesson: "started" is not the same as "ready."*

**3. A named volume is the bodega (storeroom) behind the store.**
If the display shelf is cleared and re-stocked every morning, your goods are not lost, because the real stock sits in the bodega. If you keep everything only on the display shelf, a clean-up deletes it all. `down -v` is the day you empty the bodega.
*Design lesson: separate the data that must survive from the containers that can be replaced.*

### Use Cases

**1. Student team handing over a project.** A new member clones the repository, copies `.env.example` to `.env`, and runs one command. The database, cache and app all start with the right settings, with no "install MySQL first" instructions.
*Design lesson: reproducible setup is part of the design, and saves hours of onboarding.*

**2. Online store test environment.** Developers need a database filled with sample products. The init script loads it on first start, and `down -v` wipes and recreates a clean copy any time.
*Design lesson: disposable environments make testing safer.*

**3. School portal that must survive a restart.** The portal's database lives in a volume, so redeploying a new version of the web container does not delete student records.
*Design lesson: stateless containers are easy to replace; stateful data needs durable storage.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- **Compose** describes services, networks and volumes in one `docker-compose.yml`; `docker compose up --build` starts the whole system.
- YAML uses **spaces** for structure; leave out the obsolete `version:` key.
- **Service names are hostnames**: the app uses `db` and `redis`, never `localhost`.
- A **named volume** keeps MySQL data; `down` keeps it, `down -v` deletes it.
- Init scripts in `/docker-entrypoint-initdb.d/` run **only on first start** with an empty volume.
- Use a **health check** with `depends_on: condition: service_healthy` so the app waits for the database.
- Put settings in `.env`, commit only `.env.example`, and give each service only the variables it needs.

### FAQs

**1. What is the difference between `docker compose down` and `docker compose down -v`?**
`down` removes containers and the network but **keeps** volumes, so your data survives. `down -v` also deletes the volumes, so the database starts empty on the next `up`.

**2. Why does my web container say `Can't connect to MySQL server on 'db'` the first time but work after a restart?**
The database was not ready yet. Add the health check and `condition: service_healthy`. A short retry loop in the app makes it even more robust.

**3. I changed `DB_PASSWORD` in `.env` and now I get `Access denied for user`. Why?**
MySQL stored the old password in the volume when it first ran. Run `docker compose down -v` to recreate the database with the new password (this deletes the data), or change the password inside MySQL.

**4. Do I need to publish the database port?**
No. The web container reaches `db:3306` over the Compose network. Publish it (for example, `3307:3306`) only if you want a tool on your own computer to connect.

**5. Can I still use XAMPP?**
Yes, for Module 4 work and for a quick look at data. From now on, the app's database is the MySQL container. Remember that XAMPP's MySQL also uses port 3306, so stop one of them if you publish the container's port.

**Next up:** In **Module 7** you will put Redis to work: a cache in front of the database, sessions, and a rate limiter.

---

## E. Guided Drills / Code Projects

> **This module is lab-first.** Use the same project folder as Module 5 (`sari-sari-web`).

### Lab Session Plan

| Meeting | Time | Activity | Where |
|---|---|---|---|
| **1** | 0:00 to 0:45 | Demo: Compose file, volumes, service names | In class |
| **1** | 0:45 to 3:00 | **Drill 1:** write the Compose file and run everything | In class (lab) |
| **2** | 0:00 to 0:30 | Review common errors | In class |
| **2** | 0:30 to 2:15 | **Drill 2:** health check, persistence test, data from XAMPP | In class (lab) |
| **2** | 2:15 to 3:00 | Start **Drill 3** (fresh-clone test) | In class (lab) |
| After class | | Finish Drill 3 and README | After class / async |

**Lab PC tips:** the first `docker compose up` downloads the `mysql` and `redis` images, which needs internet and a few minutes. Stop other Docker containers first (`docker ps`), keep your work on a flash drive or cloud folder, and never save passwords on a shared PC.

### Drill 1 (Guided): Compose Up with App, MySQL and Redis — *Meeting 1*

**Step 1.** Stop leftovers from Module 5 so ports are free.

```powershell
cd sari-sari-web
docker ps
docker stop web
docker rm web
```

(If `docker ps` shows nothing, skip the last two commands.)

**Step 2.** Create `.env` and `.env.example` in the project folder with the contents from section B7. Use your own passwords in `.env`.

```powershell
Copy-Item .env.example .env
```

```bash
cp .env.example .env
```

Then edit `.env` and replace each `change_me` value.

**Step 3.** Make sure `.gitignore` and `.dockerignore` both contain `.env`.

**Step 4.** Confirm that `schema.sql` is in the project folder and still contains `USE sari_sari;`.

**Step 5.** Create `docker-compose.yml` using the file in section B2. Type it carefully; the indentation matters.

**Step 6.** Check the file, then start the system.

```powershell
docker compose config
docker compose up --build
```

`docker compose config` should print the complete file with your values filled in. If it prints an error, fix the line number it reports. Do not share its output.

**Step 7.** Watch the log. MySQL initializes first (this can take a minute), then the web service starts. (Abbreviated; your output will differ.)

```text
db-1     | ... [Server] /usr/sbin/mysqld: ready for connections ...
web-1    | [INFO] Starting gunicorn ...
web-1    | [INFO] Listening at: http://0.0.0.0:5000
```

**Step 8.** Open a **second terminal** in the same folder and check the status.

```powershell
docker compose ps
```

```text
NAME                    SERVICE   STATUS                    PORTS
sari-sari-web-db-1      db        Up 50 seconds (healthy)   3306/tcp, 33060/tcp
sari-sari-web-redis-1   redis     Up 50 seconds             6379/tcp
sari-sari-web-web-1     web       Up 40 seconds             0.0.0.0:5000->5000/tcp
```

(Container names depend on your folder name. Some versions show more columns.)

**Step 9.** Open `http://localhost:5000`. You should see the four sample items from `schema.sql`. Add, edit and delete one to confirm that CRUD works.

**Step 10.** Test Redis and MySQL from inside their containers.

```powershell
docker compose exec redis redis-cli ping
docker compose exec db mysql -u tindahan -p sari_sari -e "SELECT name, stock FROM items;"
```

```text
PONG
```

(MySQL asks for the password you put in `DB_PASSWORD`, then prints the item table.)

**Step 11.** Press `Ctrl+C` in the first terminal, then run `docker compose down`.

### Drill 2 (Semi-Guided): Health Check, Persistence and Your Real Data — *Meeting 2*

**Part A: prove why the health check matters.**

1. Temporarily **delete** the `healthcheck:` block of `db` and change the `web` dependency to `condition: service_started`.
2. Run `docker compose down -v`, then `docker compose up`. Does the web container fail or restart with `OperationalError (2003)`? Copy the error line into your notes.
3. Restore the health check and `service_healthy`. Run `down -v` and `up` again. Explain in one sentence what changed.

**Part B: prove that the volume works.** Complete this table by running each step and writing down what you see.

| Step | Command or action | Item you added is still there? (Yes/No) |
|---|---|---|
| 1 | `docker compose up -d`, add an item named `Coffee sachet` in the browser | n/a |
| 2 | `docker compose down`, then `docker compose up -d` | ? |
| 3 | `docker compose down -v`, then `docker compose up -d` | ? |

Write **one sentence** explaining the difference between steps 2 and 3.

**Part C: bring in your XAMPP data.**

1. Export your `sari_sari` database from phpMyAdmin (section B9).
2. Replace `schema.sql` with the export (keep a backup copy).
3. Run `docker compose down -v` and `docker compose up --build`.
4. Confirm that the items you created in XAMPP appear in the browser.

**Checks:** `docker compose ps` shows `(healthy)` for `db`; data survives `down` but not `down -v`; your own items appear after the import.

### Drill 3 (Challenge): Fresh Clone and a Clean Handover — *after class*

**Requirements.** Prove that someone else can run your project, and make the repository ready for a handover.

**Acceptance criteria:**

- After `git clone` into a **new folder**, `cp .env.example .env`, and one `docker compose up --build`, the app works at `http://localhost:5000` with **no other steps**.
- `.env` is **not** in the repository; `.env.example` **is**.
- The repository has a `.gitattributes` file (section B10).
- The database port is **not** published, **and** you can explain how to publish it safely as `3307:3306`.
- The `web` service receives **no** `DB_ROOT_PASSWORD` (check with `docker compose exec web env`).
- You break the setup on purpose twice and fix it using logs: (a) set `DB_HOST=localhost` in the Compose file; (b) change `DB_PASSWORD` in `.env` without recreating the volume. Record the error message and the fix for each in your README.
- Your README has a **"Run with Docker Compose"** section: prerequisites, setup steps (`.env`), the run command, how to stop, and how to reset the data (`down -v`).

**Hints (not full steps):** `docker compose logs web` shows the real error. `docker compose exec web env` lists the container's variables. Search the output for `DB_`.

### Graded Deliverable: Working Compose File

| Item | Details |
|---|---|
| Output | **Working Compose file**: `docker compose up` runs app + MySQL + Redis |
| Contents | Repository with `docker-compose.yml`, `Dockerfile`, `schema.sql`, `.env.example`, `.gitignore`, `.dockerignore`, `.gitattributes` and a README with "Run with Docker Compose" |
| Due | At the start of your first **Module 7** meeting (week of Feb 1 to 6), unless your instructor sets a different time |
| Submission | Repository URL on the learning platform. Be ready to run `docker compose up` live from a fresh clone |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Compose file correctness | 30 | Three services run; service names used as hosts; no `version:` key |
| Database setup | 20 | MySQL with a named volume and init script; data persists across `down` |
| Health check and start order | 15 | `service_healthy` used with a working `healthcheck` |
| Configuration and secrets | 15 | `.env` ignored; `.env.example` committed; no passwords in files or Git history |
| README and fresh-clone test | 15 | A classmate can run it by following the README only |
| Troubleshooting notes | 5 | The two deliberate failures documented with cause and fix |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `yaml: line N: mapping values are not allowed in this context` | Tabs or wrong indentation in YAML | Use spaces only; align children under their parent |
| `the attribute 'version' is obsolete` (warning) | Old tutorial syntax | Delete the `version:` line |
| `The "DB_PASSWORD" variable is not set. Defaulting to a blank string.` | `.env` is missing, misnamed, or in another folder | Create `.env` next to `docker-compose.yml` (watch for `.env.txt`) |
| `service "web" depends on undefined service "db"` | Spelling mismatch between service names | Make the names identical |
| `service "db" refers to undefined volume dbdata` | Missing top-level `volumes:` block | Add `volumes:` with `dbdata:` at the bottom |
| Web logs show `OperationalError (2003)` for host `db` | App started before MySQL was ready, or wrong host | Add the health check and `service_healthy`; check `DB_HOST: db` |
| `OperationalError (1045) Access denied for user` | Password in `.env` differs from the one stored in the volume | `docker compose down -v`, then `up` (this deletes data) |
| `Unknown database` or empty tables | Init script did not run (volume already existed) or database name mismatch | Run `down -v`; make `DB_NAME` equal the name in `schema.sql` |
| `db` stays `unhealthy` | MySQL failed to start, or the check is wrong | `docker compose logs db`; verify the `test:` line |
| `Bind for 0.0.0.0:3306 failed: port is already allocated` | You published `3306:3306` and XAMPP uses that port | Remove the `ports:` entry, use `3307:3306`, or stop XAMPP MySQL |
| `exec ... no such file or directory` for a script | Windows line endings (CRLF) in a script | Convert to LF and add `.gitattributes` |
| Changes to `app.py` do not show | The image was not rebuilt | `docker compose up --build` |

### Stretch Goal (optional)

Add a **named network** or a second app copy (`web2`) to see how services share the network, or add a `restart: unless-stopped` policy to `web`. Describe in your README what each change does, and which problems it solves or creates (for example, two web copies cannot both publish port 5000).

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** In a Compose project, what should the Flask app use as the MySQL host?

- A. `localhost`
- B. `127.0.0.1`
- C. `db`, the name of the MySQL service
- D. The IP address printed by `ipconfig` on your computer

**Correct Answer: C**
Compose gives every service a hostname equal to its service name on the shared network. A and B point back to the web container itself, which is the most common mistake, and D is a host address that is not stable and bypasses Compose.

---

**Question 2.** You run `docker compose down`. What happens to the data in the `dbdata` named volume?

- A. It is deleted immediately
- B. It is kept, and is used again at the next `up`
- C. It is copied to your Desktop
- D. It is kept only if the containers are still running

**Correct Answer: B**
`down` removes containers and networks but keeps named volumes. A describes `down -v`, which is the command that deletes them.

---

**Question 3.** What is wrong with this file?

```yaml
services:
  web:
    build: .
    depends_on:
      - db
  db:
    image: mysql:8
```

- A. `depends_on: - db` waits only for the `db` container to **start**, not for MySQL to be **ready**, so the app may still fail to connect
- B. `depends_on` cannot use a list
- C. `image: mysql:8` is not a valid image name
- D. A Compose file must always start with `version:`

**Correct Answer: A**
Readiness needs a `healthcheck` plus `condition: service_healthy`. D is outdated advice; the `version:` key is obsolete.

---

**Question 4.** You change `MYSQL_PASSWORD` in `.env`, then run `docker compose up`. The app now fails with "Access denied." Why?

- A. Compose ignores `.env` files
- B. Redis is blocking the connection
- C. MySQL created the user with the old password when the volume was first initialized, and the init step does not run again
- D. The new password is too short

**Correct Answer: C**
MySQL's environment variables are used only when the data directory is empty. B is wrong because Redis plays no part in this login.

---

**Question 5.** (Design reasoning) Your `web` service uses `env_file: .env`, and `.env` also holds `DB_ROOT_PASSWORD`. A classmate says that is fine because "everything is in one place." Which response is best?

- A. Agree, because fewer lines are easier to read
- B. Disagree, because `.env` files are not allowed in Compose
- C. Agree, since the web container needs root to create tables
- D. Disagree: the web container does not need the root password, and a bug or a leaked log in that service could expose it. Pass each service only the variables it needs (least privilege)

**Correct Answer: D**
The app logs in as a normal database user; the root password is only for the database container. A trades safety for a small convenience.

---

**Question 6.** (Short scenario) A teammate edits `schema.sql` to add a `suppliers` table, runs `docker compose up --build`, and the table is missing. Explain why, and what they must do.

**Model Answer:** The init scripts in `/docker-entrypoint-initdb.d/` run only when the MySQL data directory is empty, and the `dbdata` volume already holds the old database. They must run `docker compose down -v` (which deletes the existing data) and then `docker compose up --build`, so the script runs on a fresh volume. In the longer term, schema changes should be applied with migrations (Module 15) rather than recreating the database.

---

**Question 7.** (Short scenario) A classmate cloned your repository and gets `The "DB_PASSWORD" variable is not set` warnings and a database login failure. What went wrong, and what should your README tell them?

**Model Answer:** `.env` is intentionally not in Git, so the clone has no real values. The README should say: copy `.env.example` to `.env`, replace every `change_me` value, and run `docker compose up --build`. It should also warn that `.env` must never be committed.
