# Module 16 — Local, VM, and Phone Deployment and Final Defense

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 16 of 16 (Final term) |
| Calendar window | Week 16, Apr 12 to 13 (one meeting). The **Final Exam / Defense window is Apr 14 to 16** |
| Scheduling note | **Final grades are due Apr 21**, and **clearance signing runs Apr 5 to 16**, so defenses are scheduled **early in the window**. Sign up for a slot as soon as your instructor opens the schedule |
| Meetings | 1 meeting of about 3 hours, then your defense slot |
| Meeting split | **First 30 minutes:** deployment model and security checklist. **Next 2 hours:** hands-on fresh-clone test, VM/phone LAN check or tunnel setup, and a mock defense. **Last 30 minutes:** questions and schedule |
| Estimated study time | About 3 hours in class + 5 to 6 hours after class (rehearsal and preparation) |
| Tools needed | Docker Desktop, Git, your finished project, a browser, and a phone or second device. Use VirtualBox for the VM route; a tunnel is optional when the examiner is off the local network |
| Focus of this module | **Deliver and defend.** Your app runs from a fresh clone, you can reach it from a phone or VM using a private LAN or tunnel, and you can explain **why** it is built the way it is |

### Learning Objectives

By the end of this module, you will be able to:

1. **Deploy** your project from a **fresh clone** with `docker compose up` on a laptop or VM.
2. **Reach** the app from a phone or second device over a trusted LAN, or use a tunnel when the examiner is off-network; keep MySQL and Redis private.
3. **Apply** a security checklist before network access: debug off, a real `SECRET_KEY`, changed default passwords, no committed `.env`, and only the app port reachable.
4. **Explain** your architecture, patterns, trade-offs and failure behavior (for example, "what happens if Redis goes down?").
5. **Defend** your individual contribution and design decisions in a live Q&A.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Fresh-clone test, demo script, pain points | Module 8 |
| Compose, `.env.example`, `down` vs. `down -v` | Module 6 |
| Debug mode is for development only; `gunicorn` in containers | Modules 4 and 5 |
| Patterns, Repository and Service layer, ORM | Module 11 |
| Scaling Plan, ADRs, design document | Modules 10 to 14 |
| App factory, migrations, Redis, `/health`, tests | Module 15 |

### What You Will Produce

A **deployed final project** (running from a fresh clone and reachable from a phone or second device over a trusted LAN or tunnel) and a **successful defense**: a 10-minute demo, a 5-minute architecture walkthrough, and a 10-minute individual Q&A.

---

## B. Main Lesson

### B1. The Deployment Model: Laptop, VM, Phone, and Tunnel

Your app runs in Docker Compose on the laptop or VM that acts as the **server**. For a nearby examiner, the app can be reached over the **trusted local network** from a phone or another VM. A **tunnel** is a separate option: it creates a **temporary public web address** that forwards traffic to a port on your laptop, for an examiner who is off-network.

```mermaid
flowchart LR
    subgraph Server laptop or VM
        A[Tunnel agent] --> W[web container<br/>port 5000]
        W --> D[(db container<br/>NOT exposed)]
        W --> R[(redis container<br/>NOT exposed)]
    end
    P[Phone or second VM] -- "http://server-ip:5000<br/>trusted LAN" --> W
    X[Examiner's browser] -- "https://random-name.example" --> T[Tunnel service]
    T -- encrypted connection --> A
```

**The rule: expose only the app port.** MySQL and Redis stay **inside** the Compose network. A published app port is reachable on the host's network; publishing a database or Redis port also lets other devices try to connect to it, and a tunnel could make it public.

| Port | Service | Reachable from outside your laptop? |
|---|---|---|
| **5000** (or the port you publish) | Flask app | **Yes**, from the trusted LAN or through a tunnel |
| 3306 | MySQL | **No** (do not publish it) |
| 6379 | Redis | **No** (do not publish it) |

> **Design lens:** a LAN port or tunnel is a deliberate path into the app. Make the path available only for the defense, and never publish database or Redis ports.

**Common mistake:** tunneling a port that serves the database or the debugger. Always check what is behind the port you expose.

### B2. Fresh-Clone Deployment

This is the Module 8 test again, with your final project. Before the defense, prove that **a stranger can run it**:

1. `git clone <your-repository-url> defense-test`
2. `cd defense-test`
3. Copy `.env.example` to `.env` and fill in **new, non-default** values.
4. `docker compose up --build`
5. Seed or load starter data (for the tracker: `docker compose exec web flask --app app seed`).
6. Open `http://localhost:5000` and `http://localhost:5000/health`.
7. Run the tests: `python -m pytest -q` (in your virtual environment).

If any step needs knowledge that is not in your README, **fix the README**.

**Common mistake:** testing only in your original folder, where untracked files and old volumes hide missing pieces.

#### Private LAN Smoke Test: VirtualBox and Phone

For a controlled classroom check, run the built-in Flask development server **without `--debug`**. It listens on all network interfaces so another device can connect:

```powershell
flask --app app run --host=0.0.0.0 --port=5000
```

The following simple Dockerfile provides the same app-only test route. `requirements.txt` must include Flask and the app's dependencies:

```dockerfile
FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

EXPOSE 5000
CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000"]
```

`EXPOSE` documents the container port. Publish it when starting the container:

```powershell
docker build -t software-design-lan-demo .
docker run --rm -p 5000:5000 software-design-lan-demo
```

By default, `-p 5000:5000` publishes on all host network interfaces. Use it only on a trusted LAN, restrict inbound TCP 5000 with the private-network firewall rule, and stop the container after the check.

This one-container example is a **networking smoke test**. The final project with MySQL and Redis still uses the complete Compose stack from Module 15; publish port 5000 for the web service only and leave database/Redis ports private.

To test from a phone, put the phone and server on the same trusted Wi-Fi, allow inbound TCP 5000 on the server's private-network firewall, and open `http://<server-ip>:5000` on the phone. Use the host or VM's LAN address, not `localhost` (which means the phone itself). If the app runs inside VirtualBox, **Bridged Adapter** is the simplest path to a phone on the same LAN. With the default NAT adapter, the guest is not reachable from other LAN devices until a port-forwarding rule is configured. In the guest, find its address with `ipconfig` (Windows) or `ip addr` (Linux).

**Keep this route private.** The Flask development server is for development and controlled classroom checks, not a public or production deployment. Do not add `--debug`. For a public tunnel or production-style final run, use the Gunicorn-based Compose setup from Modules 5 and 15. See Flask's [externally visible server guidance](https://flask.palletsprojects.com/en/stable/quickstart/) and [development server warning](https://flask.palletsprojects.com/en/stable/server/), Docker's [port publishing guide](https://docs.docker.com/engine/network/port-publishing), and the [VirtualBox 7.2 User Manual](https://download.virtualbox.org/virtualbox/UserManual.pdf).

### B3. Tunnel Options

Use one of these if the examiner cannot join your LAN or the instructor requires a public URL. Features, free-tier limits and menus change, so **check the current documentation** for the tool you pick.

| Tool | Basic idea | What you typically need | Good for |
|---|---|---|---|
| **ngrok** | A command-line agent that gives your local port a public URL | An account and an **auth token** (set up once) | A quick public link with a request inspector |
| **VS Code port forwarding (Dev Tunnels)** | Forward a port from the **Ports** panel in VS Code | Signing in with a supported account | No extra install if you already use VS Code |
| **Cloudflare Tunnel** | `cloudflared` creates a temporary public URL | The `cloudflared` program installed | A quick temporary URL without a long setup |

**Commands (once the tool is installed and set up):**

```powershell
ngrok http 5000
```

```powershell
cloudflared tunnel --url http://localhost:5000
```

For **VS Code port forwarding**: open the **Ports** panel, choose **Forward a Port**, enter `5000`, and set the **visibility** (private or public) as needed. Signing in is required.

Each tool prints a **public URL** (usually HTTPS). Open it on **another device** (such as your phone on mobile data) to prove it works from outside your laptop. A tunnel is optional when the examiner and server can use the same trusted LAN.

**Important behaviors to know (check the docs for details):**

- The URL is usually **temporary** and **may change** each time you restart the tunnel.
- Free plans have **limits** and sometimes show an interstitial page.
- The tunnel is **only up while your laptop, Docker and the tunnel agent are running**.

**Common mistakes:**

- Closing the terminal that runs the tunnel and wondering why the link died.
- Sending a link to the examiner before testing it from a second device.
- Leaving the tunnel running after the defense.

### B4. Security Before You Expose Anything

Anyone who can reach the app over a LAN or public URL can use it. Run this checklist **before** starting network access.

| # | Check | How to verify |
|---|---|---|
| 1 | **Debug mode is off.** Flask's debugger can run code on your computer | For a tunnel, `docker compose logs web` shows **gunicorn**; for a private LAN smoke test, the command has no `--debug` and logs do not say "Debugger is active" |
| 2 | **A real `SECRET_KEY`** (long and random) | Generate one (below) and put it in `.env` |
| 3 | **Default passwords changed** (database user, root, any admin) | No `change_me`, `tindahan_pw`, `root` with an empty password anywhere |
| 4 | **`.env` is not in Git** | `git ls-files` must show `.env.example` but **not** `.env` |
| 5 | **Only the app port is published** | `docker compose ps` shows `5000` published, and **no** 3306 or 6379 on the left side of a port mapping |
| 6 | **No stack traces** shown to users | Visit a missing page and trigger a bad input; you should see friendly messages |
| 7 | **Rate limiting is on** | The limiter returns `429` when you exceed the limit |
| 8 | **Queries are parameterized or use the ORM** | Search for f-strings inside SQL |
| 9 | **Network access is limited to the defense** | Keep a LAN test on the trusted classroom network; share a tunnel URL only with examiners |
| 10 | **Plan to stop the app or tunnel after the defense** | Stop the server, tunnel and any temporary port-forwarding rule |

**Generate a strong secret key:**

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

```text
(64 random characters, different every time)
```

Copy the output into `SECRET_KEY=` in `.env`. Never commit it.

**Be honest about limits.** A student project usually has **no login system and no CSRF protection** on its forms. Anyone who can reach the app over the LAN or tunnel could add or delete records. Use throwaway data, limit LAN access to the trusted defense network, share a tunnel URL only with examiners, and **say so in your defense** as a known limitation with the fix you would make (authentication, a CSRF token library such as Flask-WTF, and HTTPS-only cookies). Recognizing a limitation is worth more than hiding it.

> **Warning:** never expose a database or Redis port to the internet, even "just for a minute." Automated scanners find open database ports within minutes.

### B5. Behind a Tunnel: What Changes

Your app now sits **behind a proxy**, and two things behave differently:

1. **The client's IP address.** Inside the app, `request.remote_addr` is the tunnel agent's address, not the visitor's. Your **rate limiter** (which counts per IP) will treat **all visitors as one client**, and may block everyone sooner than expected. During a demo this is usually fine (raise the limit), but you should understand it.
2. **HTTPS.** The tunnel usually provides HTTPS to the browser, and talks to your app over plain HTTP locally. Do not hard-code `http://` links. Use `url_for(...)`.

Proxies send the real client address in the **`X-Forwarded-For`** header. Flask can be told to trust it with Werkzeug's `ProxyFix`:

```python
from werkzeug.middleware.proxy_fix import ProxyFix

if app.config.get("BEHIND_PROXY"):
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1)
```

With one proxy in front, `request.remote_addr` becomes the forwarded client address (for example `203.0.113.7`) instead of `127.0.0.1`.

> **Warning:** only enable `ProxyFix` when the app really is behind **one** proxy you control. If the app is reachable directly, a visitor can fake the header and dodge your rate limiter. Make it a **config option** (`BEHIND_PROXY`) and turn it on only during the tunnel demo.

### B6. The Defense: Format and What Examiners Look For

| Part | Time | What happens |
|---|---|---|
| **Demo** | 10 minutes | You start from a clean state, show the main features, Redis behavior (cache hit and miss, rate limit or job), `/health`, and the app working from a phone or second device over a trusted LAN or tunnel |
| **Architecture walkthrough** | 5 minutes | You show your diagrams (use case, class, sequence, ERD), the layering, your patterns, and the Scaling Plan decisions |
| **Individual Q&A** | 10 minutes | Questions on **your** design decisions, trade-offs and code. Each team member answers separately |

Examiners look for four things:

1. **It works**, from a clean start, without surprises.
2. **You understand it:** you can explain why each part exists.
3. **You know the trade-offs:** you can say what you gave up and what would change your mind.
4. **It is yours:** your Git history and your answers show your own contribution.

**A suggested demo script (10 minutes):**

| Time | Show | Say |
|---|---|---|
| 0:00 to 1:00 | README and repository; `docker compose up` already running | "Here is the project, how to run it, and what is inside." |
| 1:00 to 4:00 | The main features in the browser | "This is the core use case. Here is how data flows." |
| 4:00 to 6:00 | `X-Cache` MISS then HIT; edit and MISS again; the rate limit or job | "This is cache-aside with a 60-second TTL and invalidation on update." |
| 6:00 to 7:30 | `docker compose stop redis`; refresh; `/health` shows `degraded` | "The app fails open: Redis is only an accelerator." |
| 7:30 to 9:00 | Open the app from a phone or second device over the selected LAN/tunnel route | "Only the app port is reachable. MySQL and Redis stay private." |
| 9:00 to 10:00 | `python -m pytest -q` | "Tests cover services, cache and routes." |

### B7. Preparing for the Q&A

Questions focus on **why**, not **what**. Practice answering in **two or three sentences**, with a **reason** and a **trade-off**.

**Model questions and answers (for the Sari-Sari example):**

| Question | A strong answer includes |
|---|---|
| **"Why is this logic in the service layer and not in the route?"** | Business rules (like "cannot oversell") must be testable without HTTP, and reusable from other entry points. Routes only translate HTTP to service calls. We can test the service with fakes and no browser. |
| **"What happens if Redis goes down?"** | The cache adapter catches Redis errors and returns a miss, so the app reads from MySQL and keeps working, only slower. The rate limiter fails open. `/health` reports `degraded`. No data is lost, because Redis is not the source of truth. |
| **"What happens if MySQL goes down?"** | The app cannot do its main job. `/health` returns 503 so a load balancer or monitor would stop sending traffic. Cached items might still be served for a short time, but writes fail. |
| **"Why SQLAlchemy and not raw SQL?"** | Safer parameter binding, models that match the class diagram, and migrations for schema changes. The cost is hidden SQL and risks like N+1, which we avoid with eager loading. (Refer to your ADR.) |
| **"Why Redis and not an in-memory dictionary?"** | With more than one web container, each would keep its own copy and show different data. Redis is shared. The cost is one more service to run. |
| **"How would you scale this to 10,000 users?"** | Measure first. Likely steps: indexes, caching, a second web container behind nginx (possible because sessions are in Redis, so the app is stateless), then a read replica for reports (accepting replication lag), and only much later sharding. |
| **"Where could stale data appear?"** | Cached items up to the TTL (60 s) if a write bypasses invalidation, and replica reads if we had replicas. Stock checks read from MySQL because they need consistency. (CAP in practice.) |
| **"What did you personally build?"** | Name specific files, commits or features, and how you tested them. Your Git history should match your answer. |
| **"What is the weakest part of your project?"** | An honest answer: for example "no authentication or CSRF protection yet; we would add Flask-WTF and a login system." Then say how you would fix it. |

**More questions to practice by yourself or with a partner:**

- Walk me through what happens when a user restocks an item, from click to database.
- Which design pattern did you use, and what problem did it remove? Which alternative did you reject?
- Why is `/health` excluded from the rate limit?
- What does your migration do, and how would you add a new column safely?
- Why do you commit `.env.example` but not `.env`?
- How do your tests avoid touching the real database and Redis?
- Which of the eight system design concepts did you implement, and which did you decide **not** to? Why?
- What is the difference between your cache TTL and your invalidation, and why do you need both?
- If you had one more week, what would you improve first?

> **Design lens:** a good defense answer has the shape **"We chose X because of requirement Y; the cost is Z; we would change it if W."** That is the same shape as an ADR.

**Common mistakes:**

- Answering "because the tutorial did it" or "because the instructor said so."
- Claiming that nothing is wrong or nothing can fail.
- Letting one teammate answer everything. Questions are **individual**.

### B8. Eight System Design Concepts Thread: Final Recap

At the defense, be able to say, for each of the eight, whether you **implemented** it, **analyzed** it, or decided it **does not apply**, with a reason:

| Concept | Typical final status | Where the evidence is |
|---|---|---|
| Caching | **Implemented** | `CacheService`, cache-aside, tests |
| Monitoring | **Implemented** | `/health`, JSON logs, timing |
| Rate limiting or async | **Implemented** (at least one) | `rate_limit.py` or an RQ job |
| Load balancing | Analyzed (instructor demo in Module 12) | Scaling Plan |
| Replication | Analyzed | Scaling Plan, replication lag and CAP |
| Sharding | Analyzed | Scaling Plan, trigger and hotspots |
| CDN | Analyzed | Scaling Plan |
| CAP theorem | Analyzed | Scaling Plan, stock vs. description example |

---

## C. Analogies and Use Cases

### Analogies

**1. A tunnel is a temporary service window in a locked store.**
The store (your laptop) stays locked, and the owner opens a small window to hand items to customers. Only the window opens, not the door to the bodega or the cash box. When the sale is over, the owner closes the window.
*Design lesson: open the smallest possible access for the shortest possible time.*

**2. The security checklist is closing the store for the night.**
Lock the bodega, put away the cash box, switch off the lights, check the gas. Skipping one step is how thieves get in. You do not rely on remembering it. You follow the same checklist every night.
*Design lesson: security is a routine, not a feeling.*

**3. A defense is explaining a house plan to the barangay council.**
They do not only ask "is the house standing?" They ask, "why is the kitchen next to the bathroom? What happens in a flood? Who built which part?" A good builder points at the plan and answers with reasons and trade-offs, and admits where a wall is weak.
*Design lesson: you are graded on your reasoning, not only on the building.*

### Use Cases

**1. A startup demo to investors.** The team runs the app on a laptop and shares a temporary link to the investors' phones. They rehearsed a fresh-clone start, tested the link on another device, and have a recorded backup. When the Wi-Fi hiccups, the demo continues.
*Design lesson: remove the risk you can control, and have a plan for what you cannot.*

**2. A school portal's security review before launch.** Before the portal goes live, a reviewer checks debug flags, default passwords, exposed ports and error pages. They find a database port open to the network and close it, which prevents a breach.
*Design lesson: a short checklist catches the mistakes that cause real incidents.*

**3. A design review at a ride-hailing company.** An engineer presents a new feature and is asked, "What happens if the cache is down? Why is this in the service layer? What did you reject?" Engineers who document decisions (ADRs) answer quickly, and the team trusts the design.
*Design lesson: decisions that are written down can be defended.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- Your **laptop or VM is the server**; reach it from a phone/second device over a **trusted LAN**, or use a **tunnel** for an off-network examiner. Expose **only the app port**.
- Test from a **fresh clone**, with a **new `.env`**, and from a **phone or second VM**. For VirtualBox, use bridged networking or configure NAT port forwarding.
- Before network access: **debug off, a real `SECRET_KEY`, changed passwords, `.env` not in Git, only the app port published**, friendly errors, rate limiting on.
- Behind a proxy, the client IP comes from `X-Forwarded-For`; trust it **only** when you control the proxy.
- Be honest about **known limitations** (no authentication, no CSRF) and how you would fix them.
- The defense: **10 min demo, 5 min architecture, 10 min individual Q&A**.
- Answer **why** questions with **a reason, a trade-off, and a trigger to change**.
- Stop the server, tunnel and temporary port forwarding when you are done.

### FAQs

**1. The tunnel URL changed after I restarted it. Is that normal?**
Yes, for many free tunnel setups the URL is temporary. Start the tunnel **before** the defense, test it, and only then share the link. Check your tool's documentation about URL behavior.

**2. The examiner cannot open the app, but it works on my laptop. What could be wrong?**
Check that the app binds to `0.0.0.0`, Docker publishes `5000:5000`, and the firewall allows the private-network connection. For VirtualBox, bridged networking puts the guest on the LAN; default NAT needs port forwarding. For a tunnel, check that the tunnel is running and try the URL on your phone using mobile data.

**3. Can I demonstrate over the LAN without a tunnel?**
Yes, if the examiner can reach the server from a phone or second VM on the trusted classroom LAN. Use `0.0.0.0`, publish only port 5000, and verify the path before the defense. Use a tunnel if the examiner is off-network or the instructor requires a public URL. `localhost` alone only proves access from the same device.

**4. Is it a problem that my app has no login?**
It is a **known limitation** that you must state. For this course, protect the demo by limiting it to trusted exam devices, using throwaway data, and closing the app and any temporary network route afterward. Explain how you would add authentication and CSRF protection.

**5. What if my teammate and I did different parts?**
That is normal. In the Q&A you will be asked about the **whole design** and about **your own parts**. Make sure you can explain the entire architecture, and point to your own commits.

**This is the last module.** Good luck at your defense, and keep the habit of recording your decisions.

---

## E. Guided Drills / Code Projects

> **This module is checklist-based.** Every drill is concrete and checkable. Drills 1 and 2 are done **in class** (the final project is yours, so bring your laptop). Drill 3 is a **mock defense**, finished after class.

### Lab Session Plan

| Time | Activity | Where |
|---|---|---|
| 0:00 to 0:30 | Deployment model, security checklist, defense format | In class |
| 0:30 to 1:15 | **Drill 1:** fresh-clone deployment and security checklist | In class (lab) |
| 1:15 to 2:15 | **Drill 2:** LAN/VM/phone route or tunnel setup and verification | In class (lab) |
| 2:15 to 3:00 | **Drill 3:** mock defense in pairs (first round) | In class |
| After class | Repeat the mock defense, write defense notes, pre-defense checklist | After class / async |

**Lab PC tips:** if Docker is unavailable for the full final stack, use the standalone Flask command for the app-only LAN smoke test, and tell your instructor **before** your defense slot so you can plan where to run the Compose defense. Do not leave real credentials or an open tunnel on a shared PC.

### Drill 1 (Guided): Fresh-Clone Deployment and Security Checklist

**Step 1.** Make sure your final code is pushed and tagged.

```powershell
git status
git push
git tag -a final-defense -m "Final defense version"
git push origin final-defense
```

```text
On branch main
nothing to commit, working tree clean
```

**Step 2.** Clone into a **new folder** and prepare `.env`.

```powershell
cd ..
git clone <your-repository-url> defense-test
cd defense-test
Copy-Item .env.example .env
```

Edit `.env`: replace **every** `change_me` value, and generate a new `SECRET_KEY`:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

**Step 3.** Start everything from a clean state.

```powershell
docker compose down -v
docker compose up --build -d
docker compose ps
```

```text
NAME                    SERVICE   STATUS                    PORTS
defense-test-db-1       db        Up 50 seconds (healthy)   3306/tcp, 33060/tcp
defense-test-redis-1    redis     Up 50 seconds             6379/tcp
defense-test-web-1      web       Up 40 seconds             0.0.0.0:5000->5000/tcp
```

(Names depend on your folder name.) In the `PORTS` column, only the **web** service should show a published port like `0.0.0.0:5000->5000/tcp`. The `3306/tcp` and `6379/tcp` entries **without** `0.0.0.0:...->` are internal only.

**Step 4.** Load starter data, and check the app and health.

```powershell
docker compose exec web flask --app app seed
curl.exe http://localhost:5000/health
```

```text
Seeded 4 categories and 4 items.
{"db":"up","redis":"up","status":"ok"}
```

**Step 5.** Run the **security checklist** from section B4. For each item, write the evidence in a file `SECURITY_CHECK.md`:

| # | Check | Evidence (command and what you saw) | Pass? |
|---|---|---|---|
| 1 | Debug off | `docker compose logs web` shows gunicorn, no "Debug mode: on" | |
| 2 | Real `SECRET_KEY` | `.env` has a 64-character value | |
| 3 | Passwords changed | No `change_me` left in `.env` | |
| 4 | `.env` not in Git | `git ls-files` shows `.env.example` only | |
| 5 | Only the app port published | `docker compose ps` output | |
| 6 | No stack traces | Visited `/does-not-exist` and a bad form | |
| 7 | Rate limit works | Sent more than the limit, saw `429` | |
| 8 | No f-string SQL | Searched the code for SQL in f-strings | |

Useful commands:

```powershell
git ls-files | Select-String "\.env"
Select-String -Path app\*.py,app\*\*.py -Pattern "debug=True"
```

```bash
git ls-files | grep "\.env"
grep -rn "debug=True" app/
```

The second command should print **nothing**.

**Step 6.** Run the tests and the linter.

```powershell
python -m pytest -q
ruff check .
```

**Checks:** the app works from a fresh clone with new secrets; only port 5000 is published; every row of `SECURITY_CHECK.md` is filled with evidence; tests pass.

### Drill 2 (Semi-Guided): Reach the App from a Phone or VM

**Goal:** reach the final app from a phone or second VM, then prove that only the app port is available.

**Part A: prepare a private LAN route.** Start the full final stack with `docker compose up --build`. For an app-only smoke test, use the Flask command or test Dockerfile in Section B2. In Docker, publish the app port with `-p 5000:5000` or Compose `ports: ["5000:5000"]`; `EXPOSE 5000` alone does not publish it. Keep the database and Redis without host `ports:` entries.

If the app runs in VirtualBox, set the adapter to **Bridged Adapter** for a direct connection from a phone on the same Wi-Fi. Find the guest IP with `ipconfig` (Windows) or `ip addr` (Linux). With the default NAT adapter, add a port-forwarding rule or change to bridged networking. Record the network mode and address in `DEPLOY_NOTES.md`.

**Part B: verify the app from another device.** On a phone or second VM on the same trusted LAN, open `http://<server-ip>:5000`, then `/health`, then one main feature. If the app is in the same VM as the browser, `http://localhost:5000` is sufficient for the VM smoke test, but it does not prove phone reachability.

**Part C: use a tunnel when the examiner is off-network or a public URL is required.** Pick **ngrok**, **VS Code port forwarding**, or **Cloudflare Tunnel**, and follow its current setup instructions. Use the Gunicorn-based Compose deployment, not the Flask development-server test path. If using `ProxyFix`, enable it only for the controlled tunnel configuration.

```text
# ngrok:         ngrok http 5000
# cloudflared:   cloudflared tunnel --url http://localhost:5000
# VS Code:       Ports panel > Forward a Port > 5000
```

Open the public URL on your phone using mobile data, then check `/health` and a friendly error page. Record the route and result in `DEPLOY_NOTES.md`.

**Part D: prove that database and Redis are not exposed.** Answer in `DEPLOY_NOTES.md`:

1. What does `docker compose ps` show in the `PORTS` column for `db` and `redis`?
2. Why must only port 5000 be published for the LAN test or tunnel?
3. For VirtualBox, what network mode did you use, and did you need port forwarding?

**Part E: close the path after testing.** Stop the Flask process or run `docker compose down`; stop any tunnel and remove temporary VirtualBox port-forwarding rules. The phone should no longer load the app.

**Checks:** the app works from a phone or second VM over LAN, or through the approved tunnel; `/health` is `ok`; database and Redis ports are private; the app and temporary network route are stopped after the test.

### Drill 3 (Challenge): Mock Defense and Defense Notes

**Requirements.** Run a **full mock defense** with a classmate who plays the examiner, then write defense notes.

**Acceptance criteria:**

- The mock defense follows the real format: **10 min demo, 5 min architecture, 10 min Q&A**, timed.
- The "examiner" asks **at least 8 questions** from section B7, including **"What happens if Redis goes down?"** and **"Why is this logic in the service layer?"**, and **2 questions of their own** based on your code.
- You answer each in **2 to 3 sentences** with a **reason and a trade-off**.
- You write **`DEFENSE_NOTES.md`** (one page) with: the **three strongest design decisions** and why; the **three weakest points** and how you would fix them; where each of the **eight concepts** stands (implement, analyze, or does not apply, with a reason); and **your personal contribution** (files, features, commits).
- You swap roles and examine your classmate.
- You complete the **pre-defense checklist** below.

**Pre-defense checklist (the day before and one hour before):**

| When | Check | Done |
|---|---|---|
| Day before | Fresh-clone deployment passes (Drill 1) | [ ] |
| Day before | `SECURITY_CHECK.md` filled; tag `final-defense` pushed | [ ] |
| Day before | Phone/second-VM LAN route or tunnel tested; network mode and address recorded | [ ] |
| Day before | Docker images already pulled; a full `up --build` was run on the defense computer | [ ] |
| Day before | Backup: a short screen recording of the full demo saved outside Git | [ ] |
| Day before | Diagrams (use case, class, sequence, ERD), ADRs and Scaling Plan open in tabs | [ ] |
| 1 hour before | Docker Desktop running; no old containers using port 5000 | [ ] |
| 1 hour before | Laptop plugged in; sleep and screen lock disabled | [ ] |
| 1 hour before | Selected route ready: VM/host IP for LAN, or tunnel URL if needed | [ ] |
| 1 hour before | Rate limit raised for the demo (and `BEHIND_PROXY` set if you use it) | [ ] |
| After the defense | **App stopped**, any tunnel stopped, temporary port-forward rules removed, `docker compose down`; real secrets not left on a shared PC | [ ] |

### Graded Deliverable: Deployed Final Project and Defense

| Item | Details |
|---|---|
| Output | **Final project, deployed from a fresh clone and defended** |
| Contents | Your GitHub repository (tag `final-defense`) with the app, tests, migrations, Docker files, `README.md`, design document (UML, ERD, ADRs, Scaling Plan), `SECURITY_CHECK.md`, `DEPLOY_NOTES.md` and `DEFENSE_NOTES.md` |
| Due | At your **defense slot (Apr 14 to 16)**. Slots are scheduled **early in the window** because final grades are due Apr 21 and clearance signing ends Apr 16 |
| Submission | Repository URL on the learning platform, plus the live defense |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Runs from a fresh clone with `docker compose up` | 15 | Works with only the README steps; no undocumented setup |
| Architecture and code quality | 20 | MVC and service layer respected; ORM and migrations; patterns used with justification; tests pass |
| Implemented concepts | 10 | At least 3 of the 8 implemented and demonstrated (caching, monitoring, and rate limiting or async) |
| Security and deployment hygiene | 10 | Checklist completed with evidence; only the app port reachable on the defense LAN or tunnel; network route closed afterwards |
| Documentation | 10 | Design document, ADRs and Scaling Plan are complete and consistent with the code; honest known limitations |
| Demo | 10 | Within time; clean start; shows cache behavior, health and the app on a phone or second VM/device over LAN or tunnel |
| Individual Q&A | 20 | Clear reasons and trade-offs; honest about weaknesses; matches the Git history |
| Git history and repository hygiene | 5 | Clear, steady commits; no secrets; `.env.example` present |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Tunnel refuses to start with an authentication error | Account token or sign-in not set up | Follow the current setup instructions for that tool, then try again |
| `'ngrok'` or `'cloudflared'` is not recognized | Not installed, or not on PATH | Install it, then open a **new** terminal |
| Phone cannot reach the app in VirtualBox | Guest uses NAT, app binds only to `127.0.0.1`, port is not published, or firewall blocks it | Use a bridged adapter or configure NAT port forwarding; bind to `0.0.0.0`, publish `5000:5000`, check the guest IP and allow TCP 5000 on the private network |
| Public URL shows `502 Bad Gateway` (or the tunnel error page) | The app is not running on port 5000 | `docker compose ps`; check that `web` is up and the port is published |
| The public URL works on your laptop but not on your phone | Wrong URL, tunnel stopped, VPN or firewall interference | Re-copy the URL; check the tunnel terminal; try mobile data |
| Everything returns `429` through the tunnel | All visitors look like one IP, and the limit is low | Raise `RATE_LIMIT` for the demo; enable `BEHIND_PROXY` (`ProxyFix`) only while behind a proxy |
| Links or redirects go to `http://` or the wrong host | Hard-coded URLs | Use `url_for(...)` |
| Error page shows a stack trace | Debug mode or no error handlers | Run with gunicorn; check the 404 and 500 handlers |
| `OperationalError (1045)` after changing passwords in `.env` | The existing volume still has the old password | `docker compose down -v`, then `up --build` (and reseed) |
| App starts but tables are missing | Migrations not applied, or `migrations/` not committed | Check the `command:` runs `flask db upgrade`; check `docker compose logs web` |
| `docker compose up` is very slow or stuck pulling | First-time image downloads on a slow connection | Pull images before the defense (`docker compose pull`) |
| The link stopped working during the demo | Laptop slept, or the tunnel terminal was closed | Disable sleep; keep the tunnel terminal open; restart the tunnel, and share the new URL |
| You freeze on a question | Nerves, or the question is unclear | Ask them to repeat it; say "my reasoning is..." and think out loud with a reason and a trade-off |

### Stretch Goal (optional)

Add **basic protection** for the demo: a simple **login** (one admin user, hashed password, session in Redis) in front of the **delete** and **restock** actions, plus a **CSRF token** on POST forms with a library such as Flask-WTF. Write **ADR-004** about what you chose and what is still missing. Being able to show that you closed your own known limitation is a strong defense moment.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It also works as a final review of deployment and defense reasoning.

**Question 1.** You run `docker compose ps` and see this in the `PORTS` column for the database service: `0.0.0.0:3306->3306/tcp`. You are about to open a public tunnel to port 5000. What should you do?

- A. Nothing, because the tunnel only forwards port 5000
- B. Open a second tunnel for 3306
- C. Remove the `ports:` mapping for the database, so it is not published, and restart. The app reaches it by service name over the Compose network
- D. Change the database password to `root`

**Correct Answer: C**
Publishing 3306 puts the database on your laptop's network interface, so other devices can try to reach it. A is tempting because the tunnel only forwards one port, but the published port is still exposed locally, which is not acceptable.

---

**Question 2.** Which is the best way to check that Flask's debugger is **not** active for your network test?

- A. Trust that it is off
- B. For the tunnel route, look at `docker compose logs web` for Gunicorn start-up lines; for the private-LAN Flask route, confirm the command has no `--debug` and the logs do not say "Debugger is active". Also search the code for `debug=True`.
- C. Ask a classmate
- D. Check the browser tab color

**Correct Answer: B**
Evidence from logs and code is what a checklist is for. A is the mindset the checklist is meant to replace.

---

**Question 3.** Your rate limiter blocks all visitors after about 100 requests when you share your tunnel URL with 30 classmates. What is the most likely cause?

- A. The app sees every request as coming from the tunnel agent's IP, so they share one counter
- B. Redis is out of memory
- C. The limit is applied to the database
- D. Gunicorn is broken

**Correct Answer: A**
Behind a proxy, `request.remote_addr` is the proxy's address unless you read `X-Forwarded-For` (with `ProxyFix`). The fix is to enable proxy handling when you control the proxy, or to raise the limit for the demo.

---

**Question 4.** Why is it risky to enable `ProxyFix` when your app is also reachable **directly** (not only through the proxy)?

- A. It makes Flask slower
- B. It disables HTTPS
- C. It deletes cookies
- D. A visitor can send a fake `X-Forwarded-For` header, and your app would trust it, which defeats IP-based rate limiting

**Correct Answer: D**
Forwarding headers are only trustworthy when set by a proxy you control. B is wrong because `ProxyFix` does not touch encryption.

---

**Question 5.** (Design reasoning) In the defense, an examiner asks: "What happens if Redis goes down?" Which answer is best?

- A. "The app crashes, so we make sure Redis never fails."
- B. "I do not know."
- C. "The cache adapter catches Redis errors and treats them as a miss, so reads go to MySQL and the app keeps working, only slower. The rate limiter fails open, and `/health` reports `degraded`. Nothing is lost, because Redis is not the source of truth. The trade-off is higher database load during the outage."
- D. "All user data is lost."

**Correct Answer: C**
It states the behavior, the reason, and the trade-off. A shows a design with a single point of failure that the course aims to avoid.

---

**Question 6.** (Short scenario) The day before your defense, a fresh clone fails with `OperationalError (1045) Access denied for user`. You changed `DB_PASSWORD` in `.env` yesterday. What happened, and what do you do?

**Model Answer:** MySQL created the user with the **old password** when the volume was first initialized, and the environment variables are not re-applied to an existing volume. Run `docker compose down -v` (this deletes the data), then `docker compose up --build`, and reseed with `flask seed`. In a fresh clone this does not happen, because the volume starts empty, which is why the fresh-clone test is valuable.

---

**Question 7.** (Short scenario) An examiner asks, "Anyone with your tunnel link could delete all your items. Is that a problem?" How do you respond?

**Model Answer:** Yes, it is a known limitation: the app has no authentication or CSRF protection. For the demo, I limit access to trusted exam devices or share the tunnel only with the examiner, use throwaway data, and close the app and temporary network route afterwards. For a real deployment, I would add a login (with hashed passwords and sessions in Redis), CSRF tokens on every POST form (for example with Flask-WTF), and HTTPS-only cookies, and restrict delete and restock to an admin role. Being clear about the limitation and the fix shows I understand the risk.

---

**Question 8.** Which statement best describes a strong answer to a "why" question in the defense?

- A. A long list of technologies
- B. "Because everyone uses it."
- C. A short answer with a **reason tied to a requirement**, the **trade-off** you accepted, and what would make you **change** the decision
- D. Repeating the definition from the slides

**Correct Answer: C**
That is the same structure as an ADR (context, decision, consequences), and it is what examiners look for. B is a popularity argument, not a design argument.
