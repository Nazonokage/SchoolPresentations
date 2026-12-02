# Module 5 — Docker Fundamentals

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 5 of 16 (Midterm term) |
| Calendar window | Week 6, Jan 18 to 23 |
| Meetings | 2 meetings of about 3 hours each. Your **Module 4 mini project is due at the first meeting**, because it is the app you containerize here |
| Meeting split | **Meeting 1:** concepts, Docker check, first Dockerfile, build and run. **Meeting 2:** connect the container to the XAMPP database, `.dockerignore`, non-root user, commands, push |
| Estimated study time | About 6 hours in class + 3 hours after class |
| Tools needed | **Docker Desktop**, VS Code, XAMPP (from Module 4), Git |
| Images assumed | `python:3.12-slim` and `gunicorn` |
| Focus of this module | **Applying commands in the computer lab.** Most of the time you build, run, break and fix |

> **Check Docker early.** Docker Desktop needs virtualization turned on and enough memory (see section B3). Test `docker --version` and `docker run hello-world` at the **very start** of Meeting 1. If your machine or lab PC cannot run Docker, tell your instructor right away so a fallback can be arranged (for example, working in pairs on a machine that can, or an instructor demo while you write the files).

### Learning Objectives

By the end of this module, you will be able to:

1. **Explain** why containers exist and how an **image** differs from a **container**.
2. **Write** a Dockerfile for a Flask app and **explain** each line, including why `requirements.txt` is copied first.
3. **Build and run** a container, map ports, and use `ps`, `logs`, `exec`, `stop` and `rm`.
4. **Connect** a container to the XAMPP database using `host.docker.internal`, and explain why `localhost` does not work from inside a container.
5. **Apply** good basics: `gunicorn` instead of the dev server, binding to `0.0.0.0`, a `.dockerignore`, and a non-root user.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Virtual environments and `requirements.txt` | Module 2 |
| `.gitignore` and keeping secrets out of Git | Module 3 |
| Flask routes, the dev server and debug mode | Module 4 |
| The CRUD app on XAMPP MySQL, and settings read with `os.environ.get(...)` | Module 4 (your mini project) |

### What You Will Produce

A **working Dockerfile** for your Module 4 Flask app (plus `.dockerignore` and an updated `requirements.txt`), pushed to your GitHub repository. The app runs in a container and talks to the **XAMPP** database that still runs on your computer. Everything moves into Docker Compose in Module 6.

---

## B. Main Lesson

### B1. Why Containers?

"It works on my machine" is one of the oldest problems in software. Your laptop has one Python version, your classmate's has another, and the server has a third. A **container** packages your app **together with everything it needs** (Python, libraries, settings), so it runs the same way anywhere.

| | **Virtual machine (VM)** | **Container** |
|---|---|---|
| What it includes | A whole guest operating system | Only your app and its libraries |
| Kernel | Its own | **Shares the host's kernel** |
| Size and speed | Gigabytes, slow to start | Often megabytes, starts in seconds |
| Isolation | Strong | Good, lighter |

**Why it matters.** You can send a teammate (or a server) the same package and know it behaves identically. This is the basis of the deployment work in Module 16.

**Common mistake:** thinking a container is a tiny VM that has its own full operating system. It shares the host's kernel, which is why it is so light.

### B2. Images, Containers and Registries

- An **image** is a read-only **template** built in **layers**. It does not run.
- A **container** is a **running instance** of an image. You can start many containers from one image.
- A **registry** (like Docker Hub) stores images so you can download them.

```mermaid
flowchart LR
    R[Registry<br/>Docker Hub] -- docker pull --> I[Image<br/>python:3.12-slim]
    D[Dockerfile<br/>your recipe] -- docker build --> Y[Your image<br/>sari-sari-web]
    I --> D
    Y -- docker run --> C1[Container 1]
    Y -- docker run --> C2[Container 2]
```

| Term | Analogy in code |
|---|---|
| Image | A **class** |
| Container | An **object** created from the class |
| Dockerfile | The class definition / recipe |

> **Design lens:** images are **immutable**: you never edit a running container to "fix" it; you change the Dockerfile, rebuild, and start a new container. That is why you can run several identical copies, which will matter for load balancing in Module 12.

### B3. Docker Desktop Requirements

**Docker Desktop** is the app that runs Docker on Windows and macOS.

- **Virtualization** must be enabled in your computer's BIOS/UEFI settings.
- On Windows, Docker Desktop normally uses **WSL 2** (Windows Subsystem for Linux).
- It needs a fair amount of **RAM** and disk space. A low-memory laptop will feel slow.

Exact requirements and installer steps change between versions, so **check the current Docker documentation** before installing. If Docker Desktop does not start, the usual causes are virtualization being off, WSL 2 missing, or too little memory.

```powershell
docker --version
docker run hello-world
```

If `hello-world` prints a message starting with `Hello from Docker!`, your setup works.

**Common mistake:** running `docker` commands while Docker Desktop is closed. The commands fail because the **Docker engine** is not running. Open Docker Desktop and wait until it says it is running.

### B4. The Dockerfile

A **Dockerfile** is a text file of instructions for building an image. This is the Dockerfile for your Flask app:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --create-home appuser
USER appuser
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
```

| Line | What it does |
|---|---|
| `FROM python:3.12-slim` | Start from an image that already has Python 3.12. `slim` is a smaller version |
| `WORKDIR /app` | Set the working folder inside the container (created if missing) |
| `COPY requirements.txt .` | Copy **only** the requirements file first |
| `RUN pip install ...` | Install the libraries while building. `--no-cache-dir` keeps the image smaller |
| `COPY . .` | Now copy the rest of your code |
| `RUN useradd --create-home appuser` | Create a normal (non-admin) user |
| `USER appuser` | From here on, run as that user, **not** as root |
| `EXPOSE 5000` | Documents that the app listens on port 5000 (it does not open the port by itself) |
| `CMD [...]` | The command that starts when the container runs |

`RUN` happens **when you build**; `CMD` happens **when you run**.

**Common mistakes:**

- Writing `CMD` as a plain string instead of a list. Use the list form (`["gunicorn", ...]`) so the process receives signals properly.
- Expecting `EXPOSE` to publish the port. You still need `-p` when you run the container (section B7).

### B5. Layer Caching

Every instruction in a Dockerfile creates a **layer**. Docker **caches** layers, and rebuilds only from the first layer that changed.

```mermaid
flowchart TD
    A[FROM python:3.12-slim] --> B[COPY requirements.txt]
    B --> C[RUN pip install<br/>slow step]
    C --> D[COPY . .<br/>your code changes often]
    D --> E[CMD]
```

That is why `requirements.txt` is copied and installed **before** the rest of the code:

- You edit `app.py` many times a day. Only the `COPY . .` layer and later ones rebuild, so the slow `pip install` is reused from the cache.
- If you copied all your code first, **every** small edit would invalidate the cache and reinstall every library.

When you rebuild, look for the word **`CACHED`** in the build output next to steps that were reused.

> **Design lens:** order Dockerfile lines from **least likely to change** (base image, dependencies) to **most likely to change** (your code). That one habit saves minutes on every build.

### B6. `gunicorn` Instead of `flask run`

The Flask development server (`flask run`) prints a warning for a reason: it is not built for real use. **gunicorn** is a production-grade WSGI server that runs your Flask app with several worker processes.

| | `flask --app app run --debug` | `gunicorn -b 0.0.0.0:5000 app:app` |
|---|---|---|
| For | Development on your own computer | Containers and deployment |
| Auto-reload and debugger | Yes | No |
| Built for many users | No | Yes |

- `app:app` means "in the file `app.py`, use the object named `app`."
- Add `gunicorn` to `requirements.txt`, or the container will not start.
- **Bind to `0.0.0.0` inside a container.** `127.0.0.1` inside a container means "only this container," so the outside world (including your browser) cannot reach it. `0.0.0.0` means "accept connections from any network interface."

> **Warning:** never run the Flask debugger in a container that anyone else can reach.

### B7. Port Mapping

A container has its own network. To reach it from your browser, **map** a host port to a container port:

```text
docker run -p 5000:5000 sari-sari-web
             │    │
             │    └── port inside the container (where gunicorn listens)
             └─────── port on your computer (what you type in the browser)
```

Format: `-p HOST:CONTAINER`. You can use a different host port: `-p 8080:5000` serves the same app at `http://localhost:8080`.

**Common mistake:** reversing the numbers. If the app listens on 5000 inside, the **right** side must be 5000.

### B8. Essential Commands

| Command | What it does |
|---|---|
| `docker build -t sari-sari-web .` | Build an image from the Dockerfile in the current folder and name (`-t`) it |
| `docker images` | List your images |
| `docker run -d --name web -p 5000:5000 sari-sari-web` | Start a container in the background (`-d`) with a name |
| `docker ps` | List running containers (`-a` shows stopped ones too) |
| `docker logs web` | Show the container's output (`-f` follows it live) |
| `docker exec -it web sh` | Open a shell **inside** the running container |
| `docker stop web` | Stop the container |
| `docker rm web` | Delete the stopped container |

Using `--rm` with `docker run` removes the container automatically when it stops, which keeps your system tidy during experiments.

**Common mistakes:**

- Starting a second container with the same `--name`. Remove the old one first (`docker rm web`).
- Rebuilding the image but forgetting to **stop and recreate** the container. A running container keeps using the old image.

### B9. `.dockerignore`

`COPY . .` copies **everything** in your folder. A `.dockerignore` file (same idea as `.gitignore`) keeps files out of the image:

```text
.venv
.git
__pycache__
*.pyc
.env
```

It makes the image smaller, builds faster, and, most importantly, keeps `.env` and other secrets from being baked into an image that someone else might receive.

### B10. Talking to XAMPP from a Container

This is the part that surprises everyone. Inside a container, **`localhost` means the container itself**, not your computer. Your XAMPP database runs on your computer, so `localhost` finds nothing.

```mermaid
flowchart LR
    subgraph Container
        A[Flask app<br/>DB_HOST=localhost] -. wrong: connects to itself .-> A
    end
    subgraph Your computer
        X[(XAMPP MySQL<br/>port 3306)]
    end
    Container -- DB_HOST=host.docker.internal --> X
```

Until Compose arrives in Module 6, use the special hostname **`host.docker.internal`** (provided by Docker Desktop), which points to your computer.

Your Module 4 app already reads its settings from environment variables, so you pass them when starting the container:

| Variable | Value |
|---|---|
| `DB_HOST` | `host.docker.internal` |
| `DB_USER` | `tindahan` |
| `DB_PASSWORD` | `tindahan_pw` |
| `DB_NAME` | `sari_sari` |

**A second surprise: the root user is not allowed from the container.** XAMPP's `root` user is allowed only from `localhost`. A connection from a container arrives from a different address, so MySQL answers with an error like `Host '...' is not allowed to connect to this MariaDB server`. Create a **dedicated user** that may connect from other addresses. In phpMyAdmin's **SQL** tab:

```sql
CREATE USER 'tindahan'@'%' IDENTIFIED BY 'tindahan_pw';
GRANT ALL PRIVILEGES ON sari_sari.* TO 'tindahan'@'%';
FLUSH PRIVILEGES;
```

The `%` means "from any host." This user can touch **only** the `sari_sari` database, which is safer than `root`.

> **Warning:** `tindahan_pw` is a learning-only password. Never reuse it anywhere real, and never open your database to the internet.

**Linux note:** on Linux, `host.docker.internal` is not defined by default. Add `--add-host=host.docker.internal:host-gateway` to `docker run`.

**Environment variables, not baked-in settings:** passing settings with `-e` keeps secrets **out of the image**. The same image works on your computer, a classmate's computer, and later in Compose, with different values each time.

### B11. Running as a Non-Root User

By default, processes inside a container run as **root** (the all-powerful user). If an attacker breaks into the app, root inside a container is far more dangerous than a limited user. The two Dockerfile lines `RUN useradd ...` and `USER appuser` make the app run with limited rights. You can check from inside the container: `whoami` should print `appuser`.

### B12. Eight System Design Concepts Thread

No concept is implemented in this module. The connections:

- **Load balancing (Module 12, demo):** it needs **identical copies** of your app. Immutable images make this possible.
- **Monitoring (Modules 12 and 15):** `docker logs` is your first window into what an app is doing. Later you will add a `/health` endpoint and structured logs.
- Keeping **settings in environment variables** keeps the app **stateless** and portable, which supports scaling.

---

## C. Analogies and Use Cases

### Analogies

**1. A container is a ready-to-go baon (packed lunch) box.**
Everything you need (rice, ulam, utensils) is packed in one box. You can eat it at school, at the office or at the park, and the meal is the same. A VM is carrying an entire kitchen with you.
*Design lesson: package the app with its dependencies so the environment stops being a variable.*

**2. An image is a recipe card; a container is the dish being served.**
You can cook the same recipe in many kitchens. If a dish comes out wrong, you do not fix it at the table; you correct the recipe and cook again.
*Design lesson: change the Dockerfile and rebuild instead of patching a running container.*

**3. `localhost` inside a container is like "my house" from inside a boarding-house room.**
If someone inside a room says "I will meet you at home," they mean *this room*, not the main house where the landlord keeps the supplies. To reach the main house you need its real address, which is `host.docker.internal`.
*Design lesson: "local" depends on where the code is running.*

### Use Cases

**1. A class project that "worked on my laptop."** One teammate has Python 3.11 and another has 3.12, and a library behaves differently. With a Dockerfile, everyone runs the identical Python version and libraries.
*Design lesson: reproducible environments save more time than any debugging tip.*

**2. An online store releasing a new version.** The team builds a new image, starts new containers from it, then stops the old ones. If something goes wrong, they restart the previous image within seconds.
*Design lesson: immutable images make releases and rollbacks predictable.*

**3. A school portal that is slow on enrollment day.** Because the app is packaged as an image, the school can start several identical containers to share the load, instead of reinstalling the software by hand each time.
*Design lesson: containers make horizontal scaling practical (you will study this in Module 12).*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- A **container** packages the app with its environment; it **shares the host kernel**, so it is lighter than a VM.
- An **image** is a read-only template; a **container** is a running instance of it.
- Order Dockerfile lines from least to most frequently changed so **layer caching** keeps builds fast.
- Use **`gunicorn`** (not `flask run`) in containers, and bind to **`0.0.0.0`**.
- `-p HOST:CONTAINER` publishes a port; `EXPOSE` only documents it.
- Inside a container, **`localhost` is the container itself**. Use `host.docker.internal` for the XAMPP database until Compose arrives.
- Keep `.env` and secrets out of images with `.dockerignore`, pass settings as environment variables, and run as a **non-root** user.

### FAQs

**1. What is the difference between `docker run` and `docker start`?**
`docker run` creates a **new** container from an image and starts it. `docker start` restarts an existing, stopped container. Most of the time in this course you will use `run` with `--rm` or `--name`.

**2. Why does my browser show nothing at `localhost:5000` even though the container is running?**
Check three things: the container is really running (`docker ps`), you mapped the port (`-p 5000:5000`), and the app binds to `0.0.0.0`, not `127.0.0.1`. `docker logs web` usually reveals the real problem.

**3. I changed my code but the container still shows the old page. Why?**
The image was built from the old code. Rebuild with `docker build`, then stop and remove the old container, and start a new one from the new image.

**4. Do I lose my data when I remove a container?**
Anything written **inside** the container is lost. Your XAMPP data is safe, because it lives outside Docker. In Module 6 you will use a **volume** so a containerized database keeps its data.

**5. Is Docker required for every project?**
No, but it is the common way to ship software today, and it makes your final project easy to run from a fresh clone, which your defense requires.

**Next up:** In **Module 6** you will use Docker Compose to run the app, a MySQL container and Redis together with one command.

---

## E. Guided Drills / Code Projects

> **This module is lab-first.** Use the **same project folder** as your Module 4 mini project (`sari-sari-web`, or your own topic).

### Lab Session Plan

| Meeting | Time | Activity | Where |
|---|---|---|---|
| **1** | 0:00 to 0:45 | Demo: images, containers, Dockerfile. Hand in your Module 4 project | In class |
| **1** | 0:45 to 1:15 | Docker check: `docker --version` and `hello-world` | In class (lab) |
| **1** | 1:15 to 3:00 | **Drill 1:** write the Dockerfile, build, run, and see the `localhost` problem | In class (lab) |
| **2** | 0:00 to 0:30 | Review the common errors from Meeting 1 | In class |
| **2** | 0:30 to 2:30 | **Drill 2:** connect the container to XAMPP; **Drill 3** start | In class (lab) |
| **2** | 2:30 to 3:00 | Push to GitHub, clean up containers | In class (lab) |
| After class | | Finish Drill 3 and the README | After class / async |

**Lab PC tips:** confirm with your instructor that Docker is available on lab PCs; image downloads need internet and disk space; keep your work on a flash drive or cloud folder; never save a real password in a file you commit.

### Drill 1 (Guided): Write, Build and Run a Dockerfile — *Meeting 1*

**Step 1.** Open the project folder and check Docker.

```powershell
cd sari-sari-web
docker --version
docker run hello-world
```

```text
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

(The first run downloads a small image, and Docker prints more lines around this message.)

**Step 2.** Activate your virtual environment, add gunicorn, and refresh `requirements.txt`.

```powershell
.venv\Scripts\Activate.ps1
pip install gunicorn
pip freeze > requirements.txt
```

```bash
source .venv/bin/activate
pip install gunicorn
pip freeze > requirements.txt
```

Open `requirements.txt` and confirm that `Flask`, `PyMySQL` and `gunicorn` appear (with version numbers, plus a few helper packages).

**Step 3.** Test `gunicorn` **before** Docker. If this fails, the container will fail too. (Start XAMPP MySQL so the page can load.)

```powershell
gunicorn -b 127.0.0.1:5000 app:app
```

> **Windows note:** `gunicorn` does not run on Windows itself, because it needs a Unix system. Skip this step if you get an error such as `No module named 'fcntl'`. The container is a Linux environment, and that is where `gunicorn` will run.

**Step 4.** Create a file named `Dockerfile` (no extension) in the project folder:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --create-home appuser
USER appuser
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
```

**Step 5.** Create a file named `.dockerignore`:

```text
.venv
.git
__pycache__
*.pyc
.env
```

**Step 6.** Build the image.

```powershell
docker build -t sari-sari-web .
docker images
```

```text
REPOSITORY       TAG       IMAGE ID       CREATED          SIZE
sari-sari-web    latest    ...            a few seconds ago ...
```

(The first build downloads the base image and installs libraries, so it takes longer. Your ID and size will differ.)

**Step 7.** Rebuild immediately and watch the cache.

```powershell
docker build -t sari-sari-web .
```

Look for the word `CACHED` beside the steps. Then edit `app.py` slightly (for example, add a comment), rebuild, and notice that the `pip install` step is **still cached**, while the `COPY . .` step runs again.

**Step 8.** Run the container **without** database settings.

```powershell
docker run -d --name web -p 5000:5000 sari-sari-web
docker ps
```

```text
CONTAINER ID   IMAGE           COMMAND                  STATUS         PORTS                    NAMES
...            sari-sari-web   "gunicorn -b 0.0.0.0…"   Up 5 seconds   0.0.0.0:5000->5000/tcp   web
```

**Step 9.** Open `http://localhost:5000`. You should see an **Internal Server Error**. This is expected. Look at why:

```powershell
docker logs web
```

```text
pymysql.err.OperationalError: (2003, "Can't connect to MySQL server on 'localhost' ([Errno 111] Connection refused)")
```

The container is running, but `localhost` inside it is the container itself, so it cannot find a database. Drill 2 fixes this.

**Step 10.** Clean up before Drill 2.

```powershell
docker stop web
docker rm web
```

### Drill 2 (Semi-Guided): Connect the Container to XAMPP — *Meeting 2*

**Goal:** the page lists items from the XAMPP database while the app runs inside the container.

**Part A: create the database user.** Start **MySQL** (and Apache for phpMyAdmin) in XAMPP. In phpMyAdmin's **SQL** tab, run the three statements from section B10.

**Part B: start the container with settings.** Fill in the command. You must supply the **host**, **user**, **password** and **database** variables using `-e NAME=value`, and the port mapping.

```powershell
docker run -d --name web -p 5000:5000 `
  -e DB_HOST=______ `
  -e DB_USER=______ `
  -e DB_PASSWORD=______ `
  -e DB_NAME=______ `
  sari-sari-web
```

(In PowerShell the backtick `` ` `` continues the line. In macOS/Linux use a backslash `\`, and on Linux add `--add-host=host.docker.internal:host-gateway`. A single long line also works.)

**Part C: verify.**

1. Open `http://localhost:5000`. You should see your items list.
2. Add an item through the form. Check in phpMyAdmin that the row exists in `items`.
3. Look at the live log while you click around:

```powershell
docker logs -f web
```

Press `Ctrl+C` to stop following. Notice how each request appears with its status code.

4. Look inside the container:

```powershell
docker exec -it web sh
whoami
ls
exit
```

```text
appuser
Dockerfile  app.py  requirements.txt  schema.sql  templates
```

**Checks:** the page loads from the container; `whoami` prints `appuser`; no `.venv` folder appears in `ls`.

### Drill 3 (Challenge): A Clean, Documented Image — *after class*

**Requirements.** Make your Docker setup tidy and repeatable, and document it so a classmate can run it.

**Acceptance criteria:**

- The image builds from a **fresh folder** after `git clone` (test this).
- After you edit **only** a template or `app.py`, rebuilding reuses the cached `pip install` layer.
- The container runs as **non-root** (`docker exec web whoami` shows a non-root name).
- The app is reachable on a **different host port** (for example, `-p 8080:5000`) with no code change.
- No `.env` file, `.venv` folder or `.git` folder exists inside the image (check with `docker exec web ls -a`).
- Your README has a **"Run with Docker"** section listing the exact `docker build` and `docker run` commands, the `CREATE USER` SQL, and a short list of **three Docker errors you hit and how you fixed them**.
- Containers are removed cleanly with `docker stop web` and `docker rm web`.

**Hints (not full steps):** `docker run --rm` removes a container when it stops. If a port is busy, change only the left number in `-p`. If something looks wrong, `docker logs` comes first.

### Graded Deliverable: Dockerfile

| Item | Details |
|---|---|
| Output | **Working Dockerfile** for your Flask app |
| Contents | Your GitHub repository (updated) with `Dockerfile`, `.dockerignore`, `requirements.txt` that includes `gunicorn`, and a README section "Run with Docker" |
| Due | At the start of your first **Module 6** meeting (week of Jan 25 to 30), unless your instructor sets a different time |
| Submission | Repository URL on the learning platform. Be ready to **show** the container running at your next meeting |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Dockerfile correctness | 30 | Builds; correct base image, layer order, `gunicorn`, `0.0.0.0`, non-root user |
| App runs in a container and uses the XAMPP database | 25 | List, add, edit and delete work from the container |
| `.dockerignore` and no secrets in the image | 10 | `.env`, `.venv` and `.git` excluded; no passwords committed |
| Commands and cleanup | 10 | Correct use of `build`, `run`, `ps`, `logs`, `exec`, `stop`, `rm` shown in the README |
| README: "Run with Docker" | 15 | Exact commands, `CREATE USER` SQL, port mapping explained |
| Troubleshooting notes | 10 | Three real errors with causes and fixes in your own words |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `error during connect` / `Cannot connect to the Docker daemon` | Docker Desktop is not running | Start Docker Desktop and wait until it reports it is running |
| Docker Desktop will not start, mentions WSL 2 or virtualization | Virtualization is off or WSL 2 is missing | Enable virtualization in BIOS/UEFI and follow the current Docker docs for WSL 2; ask your instructor for a fallback if it still fails |
| `failed to compute cache key ... "/requirements.txt": not found` | `requirements.txt` is missing or in the wrong folder | Run `docker build` from the folder that contains both the Dockerfile and `requirements.txt` |
| `gunicorn: executable file not found` or `command not found` | `gunicorn` is not in `requirements.txt` | `pip install gunicorn`, refresh `requirements.txt`, rebuild |
| `ModuleNotFoundError: No module named 'flask'` in `docker logs` | Requirements file is empty or was not refreshed | Run `pip freeze > requirements.txt` with the venv active, then rebuild |
| `Failed to find attribute 'app' in 'app'` | The variable in `app.py` is not named `app` | Match `module:variable` in `CMD`, or rename the variable |
| `Bind for 0.0.0.0:5000 failed: port is already allocated` | Another program or container uses port 5000 | Stop it, or use `-p 5001:5000` and browse to port 5001. (macOS may use port 5000 for another service.) |
| Container exits immediately | The app crashed at startup | `docker ps -a`, then `docker logs web` to read the error |
| Page loads but shows `OperationalError (2003)` for `localhost` | DB host still `localhost` | Pass `-e DB_HOST=host.docker.internal` |
| `Host '...' is not allowed to connect to this MariaDB server` (error 1130) | Using `root`, which XAMPP allows only from localhost | Create the `tindahan` user with `@'%'` and use it |
| `Can't connect to MySQL server on 'host.docker.internal'` | MySQL is stopped, a firewall blocks it, or the server only listens on `127.0.0.1` | Start MySQL in XAMPP; allow it through the firewall; if your MySQL config has a `bind-address` set to `127.0.0.1`, ask your instructor how to change it safely |
| `Conflict. The container name "/web" is already in use` | An old container with that name exists | `docker rm web` (stop it first if it is running) |
| New code does not appear | Container is still using the old image | Rebuild, then `docker stop web`, `docker rm web`, `docker run ...` again |

### Stretch Goal (optional)

Compare image sizes. Change `FROM python:3.12-slim` to a non-slim `python:3.12` in a copy of the Dockerfile, build it with another name (`-t sari-sari-web-big`), and compare the `SIZE` column in `docker images`. Write two sentences on why smaller images matter (download time, fewer files to attack).

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** What is the relationship between an image and a container?

- A. A container is a template, and an image is a running copy of it
- B. They are two names for the same thing
- C. An image is a read-only template; a container is a running instance made from it
- D. An image needs a full guest operating system; a container does not

**Correct Answer: C**
An image is the template, and one image can start many containers. A reverses the roles, and D describes a VM versus a container, which is a different comparison.

---

**Question 2.** Look at this Dockerfile fragment. What is the main problem?

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
```

- A. `WORKDIR` must come before `FROM`
- B. Copying all the code before installing dependencies means every code edit invalidates the cache and reinstalls the libraries
- C. `--no-cache-dir` is not a valid option
- D. `slim` images cannot run Flask

**Correct Answer: B**
Any change to any file changes the `COPY . .` layer, so the slow `pip install` below it runs again. A is wrong because `FROM` must always be first.

---

**Question 3.** Your container is running with `-p 5000:5000`, but the browser cannot connect. The app was started with `flask run`. What is the most likely cause?

- A. The app is listening on `127.0.0.1` inside the container, so outside connections are refused
- B. Docker does not support port 5000
- C. Flask cannot run inside containers
- D. The image has too many layers

**Correct Answer: A**
Inside a container, `127.0.0.1` only accepts connections from the container itself; bind to `0.0.0.0` (and use gunicorn). B and C are false statements.

---

**Question 4.** Your containerized Flask app must reach the XAMPP database on your computer. Which `DB_HOST` value works with Docker Desktop?

- A. `localhost`
- B. `127.0.0.1`
- C. `0.0.0.0`
- D. `host.docker.internal`

**Correct Answer: D**
`host.docker.internal` points to your computer from inside the container. A and B point back to the container itself, which is why they fail, even though they work when running Flask directly on your machine.

---

**Question 5.** (Design reasoning) A teammate suggests putting the database password directly in the Dockerfile with `ENV DB_PASSWORD=tindahan_pw`, "so nobody has to type it." Why is this a poor design choice, and what is the better approach?

- A. It is fine, because images are private by default
- B. It slows the build; use `ARG` instead
- C. The password becomes part of the image, so anyone who receives or inspects the image can read it; passing it at run time with `-e` (or, later, a `.env` file) keeps secrets out of the image
- D. Environment variables cannot be set in Docker

**Correct Answer: C**
Anything written in the Dockerfile is stored in the image layers. A is a dangerous assumption, since images get shared and pushed to registries.

---

**Question 6.** (Short scenario) You edited `templates/index.html`, rebuilt the image, but the browser still shows the old page. `docker ps` shows the container `web` was started yesterday. What happened, and what exact steps fix it?

**Model Answer:** The running container was created from the **old image**; rebuilding makes a new image but does not change containers that already exist. Stop and remove the old container (`docker stop web`, `docker rm web`), then start a new one from the rebuilt image with `docker run ...`. Refresh the browser (a hard refresh if needed).

---

**Question 7.** (Short scenario) The log shows `Host '172.17.0.1' is not allowed to connect to this MariaDB server` when your container connects as `root`. Explain why this happens and how you would fix it without making the database more dangerous than necessary.

**Model Answer:** XAMPP's `root` user is allowed only from `localhost`, and a container connects from a different address. Create a **dedicated user** (for example `'tindahan'@'%'`) with privileges only on the `sari_sari` database, and use it in `DB_USER` and `DB_PASSWORD`. This avoids opening `root` to every host, and limits damage if the password leaks.
