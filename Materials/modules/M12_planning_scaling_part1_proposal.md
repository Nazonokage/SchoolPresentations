# Module 12 — Planning & Scaling, Part 1 + Final Project Proposal

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 12 of 16 (Pre-final term) |
| Calendar window | Week 12, Mar 8 to 13 (one meeting). Mar 10 is a holiday, so Wednesday sections lose that day: your instructor will merge or move content to async work |
| Meetings | 1 meeting of about 3 hours, plus async work. The **Pre-final Exam is Mar 15 to 17** |
| Meeting split | **About 90 minutes:** scaling concepts (your instructor's deck for this module) and the eight system design segments. **About 60 minutes:** nginx load-balancing demo and Scaling Plan practice. **Remaining time:** proposal work |
| Estimated study time | About 3 hours in class + 4 hours after class (proposal and exam review) |
| Tools needed | A text editor and Git. For the optional demo: Docker Desktop, your Module 6 Compose setup |
| Focus of this module | **Thinking about growth, and committing to a project.** Most concepts here are **analyzed in writing**, not coded. Only caching, monitoring and one of rate limiting or async are implemented later |

> This guide extends your instructor's slides for this module with explanations, examples and labs. If a term or a number differs from the slides, **follow your instructor's slides**.

### Learning Objectives

By the end of this module, you will be able to:

1. **Compare** vertical and horizontal scaling, and **explain** when *not* to scale.
2. **Explain** load balancing, caching layers, replication, sharding, CDNs, asynchronous processing and monitoring, each with one benefit and one risk.
3. **Apply** the CAP theorem to real situations such as cache staleness and read replicas.
4. **Describe** why stateless apps are easier to scale, and how rate limiting protects them.
5. **Write** a Final Project Proposal (scope, features, design doc v1) and fill in a Scaling Plan template for the eight concepts.
6. **Distinguish** latency from throughput, interpret P95/P99 response times, and make a rough workload estimate with stated assumptions.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Quality attributes and design trade-offs | Module 1 |
| Docker Compose, services, volumes | Module 6 |
| Redis cache-aside, TTL, sessions, rate limiting | Module 7 |
| Pain points and your audit | Modules 8 and 9 |
| Non-functional requirements, design document with a Scaling Plan placeholder | Module 10 |
| Patterns, Repository and Service layer, ORM, read replicas (brief) | Module 11 |

### What You Will Produce

A **Final Project Proposal** (scope, features, design doc v1), a rough workload estimate with its assumptions, and a **Scaling Plan template** with all eight concepts listed, started in your repository. The completed plan (with all eight written up) is drafted in Module 13 and finalized with your design document.

---

## B. Main Lesson

### B1. Scalability: Vertical vs. Horizontal

**Scalability** means a system keeps working acceptably when the **load grows** (more users, more data, more requests).

| | **Vertical scaling** (scale up) | **Horizontal scaling** (scale out) |
|---|---|---|
| What you do | Give one machine more CPU, RAM, disk | Add **more machines** (or containers) |
| Difficulty | Easy: no code changes | Harder: the app must work with several copies |
| Limit | A single machine has a ceiling | Much higher ceiling |
| Failure | One machine failing stops everything | Others keep serving |
| Cost curve | Big machines get expensive fast | Cheaper units, but more to manage |

**When *not* to scale.** Scaling adds cost and complexity. Before adding anything, **measure** where the real bottleneck is. Many "slow" apps need an **index**, a **cache**, or a fix to an N+1 query (Module 11), not ten servers. For a student project with a handful of users, the right scaling plan often says **"does not apply yet, and here is the trigger that would change that."**

> **Design lens:** the Scaling Plan is a **thinking exercise about trade-offs**, not a shopping list. A strong answer says *"we do not need X because our requirement NFR-2 only expects 50 users, and here is how we would add it later."*

**Common mistake:** adding technology (a queue, a replica, a load balancer) because it sounds impressive, with no requirement that needs it.

### B2. Statelessness and Rate Limiting

A **stateless** app keeps **no user-specific memory** inside one copy. Anything that must be remembered between requests (sessions, carts, counters) lives **outside** (Redis, the database).

| Stateful (hard to scale) | Stateless (easy to scale) |
|---|---|
| Session stored in one container's memory | Session stored in Redis |
| Uploaded files saved on one container's disk | Files in shared storage |
| Settings hard-coded or edited on the server | Settings from environment variables |

Why it matters: with several copies behind a load balancer, **any copy must be able to serve any user**. This is the reason you moved sessions to Redis in Module 7.

**Rate limiting** (Module 7) protects a stateless app from floods: a fixed-window counter in Redis returns **429** when a client exceeds a limit. In a scaled system, the counter must live in a **shared** place (Redis), or each copy would count separately.

### B3. Load Balancing

A **load balancer** receives requests and distributes them across several copies of your app.

```mermaid
flowchart LR
    U[Users] --> LB[Load balancer<br/>nginx]
    LB --> A1[web1]
    LB --> A2[web2]
    A1 --> R[(Redis<br/>shared sessions)]
    A2 --> R
    A1 --> D[(MySQL)]
    A2 --> D
```

| Strategy | How it picks | Good for | Caution |
|---|---|---|---|
| **Round robin** | Takes turns: 1, 2, 1, 2... | Similar requests, similar servers | Ignores how busy each server is |
| **Least connections** | Sends to the server with the fewest active requests | Requests that take different amounts of time | Slightly more bookkeeping |
| **IP hash / sticky sessions** | The same client always goes to the same server | Apps that keep session state **inside** a server | Uneven load; a failed server loses its users' sessions |

**Sticky sessions vs. stateless apps.** Sticky sessions are a workaround for stateful apps. If you make the app **stateless** (sessions in Redis), you do not need them, and any server can take any request. That is the better design.

A load balancer also provides **health checks** (stop sending traffic to a broken copy) and a single public entry point.

**The nginx demo (instructor demo; follow along if you can).** Two copies of a tiny Flask app, plus nginx, plus Redis. The app answers `/whoami` with its own instance name and a visit counter stored in a Redis session.

`nginx.conf`:

```nginx
upstream app_servers {
    server web1:5000;
    server web2:5000;
}

server {
    listen 80;

    location / {
        proxy_pass http://app_servers;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

To try other strategies, add one line inside `upstream`: `least_conn;` or `ip_hash;`. Round robin is the default when you write nothing.

`lb_app.py`:

```python
import os

import redis
from flask import Flask, jsonify, session
from flask_session import Session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "demo-only")
app.config["SESSION_TYPE"] = "redis"
app.config["SESSION_REDIS"] = redis.Redis(
    host=os.environ.get("REDIS_HOST", "localhost"))
Session(app)


@app.route("/whoami")
def whoami():
    session["visits"] = session.get("visits", 0) + 1
    return jsonify(instance=os.environ.get("INSTANCE", "?"),
                   visits=session["visits"])
```

`requirements.txt`:

```text
Flask
Flask-Session
redis
gunicorn
```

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
CMD ["gunicorn", "-b", "0.0.0.0:5000", "lb_app:app"]
```

`docker-compose.yml`:

```yaml
services:
  web1:
    build: .
    environment:
      INSTANCE: web1
      REDIS_HOST: redis
      SECRET_KEY: ${SECRET_KEY}
    depends_on:
      - redis
  web2:
    build: .
    environment:
      INSTANCE: web2
      REDIS_HOST: redis
      SECRET_KEY: ${SECRET_KEY}
    depends_on:
      - redis
  redis:
    image: redis:7
  nginx:
    image: nginx:1.27
    ports:
      - "8080:80"
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      - web1
      - web2
```

Put `SECRET_KEY=any-long-random-text` in a `.env` file, then:

```powershell
docker compose up --build
```

In a second terminal, make six requests that **keep the same cookie**:

```powershell
$s = New-Object Microsoft.PowerShell.Commands.WebRequestSession
1..6 | ForEach-Object { (Invoke-WebRequest -UseBasicParsing -WebSession $s http://localhost:8080/whoami).Content }
```

```bash
for i in 1 2 3 4 5 6; do curl -s -b cookies.txt -c cookies.txt http://localhost:8080/whoami; done
```

**Expected pattern** (the instance alternates, while the visit counter keeps climbing):

```text
{"instance":"web1","visits":1}
{"instance":"web2","visits":2}
{"instance":"web1","visits":3}
{"instance":"web2","visits":4}
{"instance":"web1","visits":5}
{"instance":"web2","visits":6}
```

This is the whole point: **different servers, one continuous session**, because the session lives in Redis. Now stop one copy with `docker compose stop web1`. The counter continues on `web2`, with the same session.

**Common mistakes:**

- Giving each copy a different `SECRET_KEY`. Keep it the same.
- Storing the session in the app's memory or a local file. The counter would reset when a different copy answers.
- Assuming nginx resolves new container addresses automatically after it has started. If you recreate a container, restart nginx.

### B4. Caching Layers

Caching can happen at **several layers**. The closer the cache is to the user, the faster the answer, and the harder it is to keep fresh.

```mermaid
flowchart LR
    B[Browser cache] --> C[CDN edge cache] --> A[App cache: Redis] --> D[Database + its own caches]
```

| Layer | What it caches | Typical use | Staleness control |
|---|---|---|---|
| **Browser** | Images, CSS, JS on the user's device | Static files | Cache headers, file names with versions |
| **CDN** (Content Delivery Network) | Copies of static files on servers **near the user** | Images, CSS, JS, downloads | Cache headers, purge |
| **Application (Redis)** | Results of expensive queries, computed pages | Item lookup, product lists | **TTL** and delete-on-write (Module 7) |
| **Database** | Recently used data pages and query plans | Automatic | Managed by the database |

**CDN in more detail.** A CDN keeps copies of your **static assets** on **edge servers** in many locations. A user in Iloilo downloads your logo from a nearby edge instead of from your laptop. That lowers **latency** (delay) and reduces load on your **origin** (your server). It is suited to files that do not change per user. Dynamic, personalized pages are usually not cached at the edge.

**Cache-aside and TTL (recap):** check the cache, on a miss read the database and store the result with a TTL; delete the key on update.

**Common mistake:** caching **per-user data** in a shared cache key, so one user sees another's data. Include the user in the key, or do not cache it.

### B5. Database Scaling

| Technique | What it is | Benefit | Risk |
|---|---|---|---|
| **Indexes** | A lookup structure on a column | Much faster reads on that column | Slower writes, more disk |
| **Vertical scaling** | A bigger database server | Simple | Has a ceiling |
| **Replication** | One **primary** (accepts writes) plus **read replicas** (copies, for reading) | Read scaling, failover copy | **Replication lag**: a replica may be slightly behind |
| **Sharding** | Splitting data across several databases by a **partition key** | Scales writes and data size | Complexity |

```mermaid
flowchart TD
    APP[App] -- writes --> P[(Primary)]
    APP -- reads --> R1[(Replica 1)]
    APP -- reads --> R2[(Replica 2)]
    P -. copies changes .-> R1
    P -. copies changes .-> R2
```

**Replication.** Writes go to the primary, and changes are copied to replicas. Read-heavy apps (most web apps) can spread reads across replicas. **Replication lag** means a user may save a change and then read an **older value** from a replica for a short time ("read-your-own-writes" problem). Replicas also give you a standby copy for **failover** (taking over if the primary dies).

**Sharding.** Instead of one big database, you split rows across several, using a **partition key**, such as `user_id` or region.

| Concern | Explanation |
|---|---|
| **Hotspots** | A bad key sends most traffic to one shard (for example, partitioning by first letter of a surname) |
| **Cross-shard queries** | A query that needs data from several shards is slow and complex |
| **Rebalancing** | Moving data when shards fill up is difficult |

Sharding is usually a **last resort**, used after indexes, caching, a bigger server and replicas are no longer enough.

> **Design lens:** the order of escalation is usually: **fix queries and indexes, then cache, then scale up, then add read replicas, then consider sharding.** Each step costs more complexity than the last.

### B6. CAP Theorem and Consistency

In a **distributed system** (data stored on several machines), a **network partition** can happen: machines cannot reach each other. The **CAP theorem** says that **during a partition**, you must choose between:

- **Consistency (C):** every read sees the latest write (or an error).
- **Availability (A):** every request gets an answer (possibly stale).

(**Partition tolerance (P)** is not optional: networks fail. So the real choice is C or A *when a partition happens*.)

| Choice | Behavior during a partition | Example |
|---|---|---|
| **CP** (consistency over availability) | Refuse some requests rather than show wrong data | A bank balance or a seat reservation |
| **AP** (availability over consistency) | Answer with possibly stale data | A social feed or a product description |

**Connections to this course:**

- **Redis cache with a TTL** is an **availability and speed** choice: you accept data that may be up to 60 seconds old.
- **Read replicas** are the same: you read possibly stale data from a copy.
- **Money, stock counts at checkout, and unique IDs** usually need **consistency**: read from the primary database.

**Common mistake:** saying "CAP means I can pick any two." The trade-off only applies **when a partition happens**, and in practice it is a spectrum of choices per feature.

### B7. Asynchronous Processing and Message Queues

Some work is **slow** (sending email, generating a report, resizing an image). If the web request waits for it, the user waits, and the server is busy. **Asynchronous processing** hands the job to a **background worker**.

```mermaid
flowchart LR
    W[Web app] -- put job --> Q[(Queue<br/>Redis)]
    Q --> K1[Worker 1]
    Q --> K2[Worker 2]
    K1 --> D[(Database)]
    W --> U[User gets 'accepted' immediately]
```

| Term | Meaning |
|---|---|
| **Queue** | A list of jobs waiting to run (Redis can act as one) |
| **Worker** | A separate process that takes jobs and does them |
| **Retry** | If a job fails, try again (with a limit) |
| **Idempotency** | Running the same job twice has the **same result** as once (for example, "set stock to 12", not "add 2") |

**Why idempotency matters:** with retries, a job may run more than once. A job like "charge the customer" must be designed so a repeat cannot charge twice.

Tools you may hear about: **RQ** (simple, uses Redis) and **RabbitMQ** (a dedicated message broker with more features). In this course, background jobs with RQ and Redis are an **optional stretch** in Module 15.

### B8. Monitoring and Observability

You cannot fix what you cannot see. **Monitoring** tells you whether the system is healthy; **observability** lets you ask *why* it is not.

| Signal | What it is | Example |
|---|---|---|
| **Logs** | A record of events | One line per request: method, path, status, duration |
| **Metrics** | Numbers over time | Requests per second, error rate, response time |
| **Traces** | The path of one request across services | Browser, app, Redis, database, with times |
| **Health checks** | A URL that reports "I am OK" | `/health` checks the database and Redis |
| **Alerts** | Automatic warnings when a number crosses a threshold | "Error rate above 5% for 5 minutes" |

In Module 15 you will implement three of these: a **`/health`** endpoint, **structured logging**, and **request timing**.

**Latency, throughput, and tail response times.** Latency is the time one request takes. Throughput is how many requests a system completes in a period. A system can complete many requests per second while some users still wait a long time. Averages can hide those slow requests, so teams also inspect percentiles:

- **P95** is the response time at or below which 95% of measured requests finish.
- **P99** is the response time at or below which 99% of measured requests finish; roughly 1% take longer.

For example, a reported P99 of 2 seconds means about 99 of 100 measured requests finished within 2 seconds, while the slowest 1% took longer. It does not mean every request took 2 seconds. Use the same measurement window and workload when comparing results.

**Back-of-the-envelope capacity estimate.** Start with a stated amount of work and a time window, then write down each assumption:

1. Average arrival rate = number of requests or jobs ÷ seconds in the window.
2. Estimate a peak rate using an explicit peak factor; average traffic is not a peak guarantee.
3. For queued jobs, rough concurrent worker demand = jobs arriving per second × average seconds to process one job. Add headroom for bursts, retries and uneven work, then validate with a load test before relying on the estimate.

This estimate is for comparing designs, not promising a production capacity number. The [two system design concept transcripts](../Back%20100%2B%20System%20Design%20Concepts%20Explained%20%E2%80%94%20Part%201.md) and [Part 2](../100%2B%20System%20Design%20Concepts%20For%20Beginners%20-%20Part%2002.md) introduce latency, throughput, queues and burst handling.

### B9. Other Planning and Scaling Topics

These topics are in your instructor's slides, and you should understand each at a "what and why" level:

| Topic | What it means | Why it matters |
|---|---|---|
| **Technical debt** | Shortcuts that save time now and cost time later (like your midterm `app.py`) | Track it, and pay it down on purpose |
| **Versioning** | Giving releases numbers, such as **semantic versioning** (`MAJOR.MINOR.PATCH`) | Users and teammates know what changed and whether it is safe to upgrade |
| **Roadmapping** | A plan of what to build and in which order | Keeps work aligned with goals (you do this with RICE in Module 13) |
| **Documentation** | README, API docs, **ADRs**, onboarding docs | Lets new people contribute quickly and keeps decisions on record |
| **CI/CD** | Continuous Integration (automatically build and test every change) and Continuous Delivery/Deployment (automatically release) | Catches problems early, makes releases routine |
| **Team and process scaling** | Code review, branching rules, clear ownership, a shared definition of "done" | A bigger team needs structure to avoid chaos |
| **When not to scale** | Measure first; scale only to a real requirement | Complexity is a cost |

### B10. The Final Project Proposal

Your **proposal** commits you to a project that you can actually finish and defend. It should be **small enough to complete** and **rich enough to show your design skills**.

**What the proposal contains:**

| Section | Content |
|---|---|
| **1. Title and one-line pitch** | What is it? Who is it for? |
| **2. Problem** | The need it addresses, in 3 to 5 sentences |
| **3. Users** | Who uses it? (at least 2 types) |
| **4. Scope** | **In scope** (what you will build) and **out of scope** (what you will not) |
| **5. Feature list** | 10 to 15 candidate features, each one line (you prioritize them in Module 13) |
| **6. Non-functional requirements** | At least 4, measurable (from Module 10) |
| **7. Stack** | Required: Flask (MVC), MySQL (or Postgres), SQLAlchemy, Redis, Docker, `pytest` |
| **8. Concepts to implement** | Which 3 of the eight, as a first guess (caching, monitoring, plus rate limiting or async) |
| **9. Risks** | What could go wrong, and a mitigation |
| **10. Design document v1** | Your Module 10 document, updated |

**Project size check.** A good scope has **about 3 to 5 core entities**, **6 to 8 must-have features**, and **two kinds of users**. If you cannot explain the whole app in two minutes, it is too big.

**Common mistakes:**

- A proposal that is a **feature wish list** without a scope boundary.
- Choosing a project that depends on an external service you cannot access or pay for.
- Copying the instructor's tracker. Choose your **own** topic.

### B11. The Scaling Plan Template

The **Scaling Plan** is a section of your design document covering **all eight concepts**. For each, you state whether it **applies**, **why**, and **what you will do**, tied to your **non-functional requirements**.

| Concept | Applies? | Why or why not (tie to an NFR) | What we do | Level |
|---|---|---|---|---|
| Caching | Yes | NFR-1: lookups under 300 ms | Redis cache-aside, TTL 60 s | **Implement** |
| Monitoring | Yes | NFR-4: we must detect failures | `/health`, JSON logs, request timing | **Implement** |
| Async processing | ? | | | Optional stretch |
| Rate limiting | ? | | | Implement (counts as the third) |
| Load balancing | ? | | | Analyze / instructor demo |
| Replication | ? | | | Analyze |
| Sharding | ? | | | Analyze |
| CDN | ? | | | Analyze |
| CAP theorem | ? | | | Analyze |

Rules: you must **address all eight**, and **implement at least three**. "Does not apply" is a valid answer **if you justify it** (for example, sharding: "our data is small, so one MySQL is enough, and the trigger to revisit is 10 million rows").

> **Design lens:** the Scaling Plan is graded on **reasoning**, not on how many technologies you include.

### B12. Eight System Design Concepts Thread

This is the module where **all eight** are introduced together:

| Concept | In this module | Where you act on it |
|---|---|---|
| Caching | Layers, cache-aside, TTL | **Implemented** (Modules 7 and 15) |
| Monitoring | Logs, metrics, traces, health checks | **Implemented** (Module 15) |
| Async processing | Queues, workers, idempotency | Optional stretch (Module 15) |
| Rate limiting | Part of statelessness | **Implemented** (Module 7, and again in Module 15 if chosen) |
| Load balancing | Strategies, nginx demo | **Instructor demo**, then analyzed |
| Replication | Primary and replicas, lag | **Analyze** (Scaling Plan, ADR) |
| Sharding | Partition key, hotspots | **Analyze** (Scaling Plan, ADR) |
| CDN | Edge caching of static assets | **Analyze** |
| CAP theorem | Consistency vs. availability | **Analyze** |

---

## C. Analogies and Use Cases

### Analogies

**1. A load balancer is the guard who directs enrollees to open windows.**
With two windows open, the guard sends the next student to whichever window is free. If one window closes, the guard stops sending students there, and nobody notices except a slightly longer wait. The guard does not need to know the students' names (stateless) because all the records are in the central file room (Redis and the database).
*Design lesson: put the shared memory in one central place so any window can serve any student.*

**2. Caching layers are the tindera's counter, the bodega and the supplier's warehouse.**
The fastest items sit on the counter (browser or app cache), the next in the storeroom (Redis), and the full stock at the supplier (the database). The counter is quick but small, and a price change must also be fixed there. A CDN is like putting a small stall in every barangay so people do not travel to the main store.
*Design lesson: speed rises as the cache gets closer to the customer, and so does the effort to keep it fresh.*

**3. CAP is two branches of a store whose phone line is cut.**
Each branch has its own price list. If the line is cut, branch A can keep selling at the last price it knew (available, maybe outdated), or it can stop selling until the line is back (consistent, but closed). Selling bread at yesterday's price is acceptable. Selling the last unit of a limited item twice is not.
*Design lesson: decide per feature whether it must be exactly right or just available.*

### Use Cases

**1. Online store on a sale day.** Traffic jumps 20 times for an hour. The team adds copies of the web app behind a load balancer and caches product pages, and the checkout keeps reading from the primary database for correct stock counts.
*Design lesson: scale the parts that need it, and protect the parts that must stay consistent.*

**2. Ride-hailing driver locations.** Positions update every few seconds. Showing a driver 3 seconds old is acceptable, so reads go to a fast, slightly stale store (availability and speed). Payment records use a consistent store.
*Design lesson: one system, different consistency choices per feature.*

**3. School portal sending grade notifications.** Sending thousands of emails inside the web request would freeze the page. The portal puts each email in a queue, and workers send them in the background with retries. Each job is idempotent, so a retry never sends two grades.
*Design lesson: move slow work out of the request, and design jobs that can safely repeat.*

**4. Video-platform design exercise (synthesis).** Start by scoping the system to **upload and watch videos**; recommendations and search can be separate problems. Set requirements for durable uploads, acceptable processing delay, fast playback start and global delivery. Sketch this flow:

```text
Uploader -> API (authorize + save metadata) -> object storage (raw video)
                                           -> queue -> encoding workers
Encoding workers -> object storage (playback renditions) -> CDN -> viewers
```

The API can issue a short-lived **pre-signed upload URL**, which lets an authorized client upload a large file directly to object storage. Keep video bytes in object storage and searchable metadata in a database. A queued worker can create playback renditions without holding the upload request open; the metadata can say `processing` until those renditions are ready. A CDN delivers cached segments near viewers, and chunked playback lets a video begin before the entire file downloads.

For this exercise only, use the interview transcript's **50 million uploads per day** as an assumed input, not as a verified fact about YouTube. That is about **579 uploads per second on average** (`50,000,000 ÷ 86,400`). Choose a peak factor and an average encoding time, estimate worker concurrency and queue growth, then explain what you would measure before adding capacity. State which data can be briefly stale (for example, a creator's updated display name) and which must not be lost (the uploaded video and ownership record).

Source: [YouTube-style system design interview transcript](../Design%20Youtube%20-%20System%20Design%20Interview.md). Its workload numbers are exercise assumptions; use them to practice estimation, not as current platform statistics.

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- **Vertical** scaling means a bigger machine; **horizontal** means more machines. Measure before you scale, and often do not scale.
- **Stateless** apps (sessions and state in Redis or the database) can run as many copies.
- A **load balancer** spreads traffic: round robin, least connections, or sticky sessions (a workaround for stateful apps).
- Caching happens in **layers** (browser, CDN, Redis, database); every cache needs a TTL and an invalidation plan.
- **Replication** scales reads but adds **lag**; **sharding** scales data and writes but adds complexity and is a last resort.
- **CAP:** during a partition, choose consistency or availability, per feature.
- **Async processing** uses queues and workers; design jobs to be **idempotent**.
- **Monitoring** uses logs, metrics, traces, health checks and alerts.
- Your **Scaling Plan** addresses all eight concepts with reasons and implements at least three.

### FAQs

**1. Do I have to build all eight concepts?**
No. You must **address all eight in writing** (applies or not, and why) and **implement at least three**: caching, monitoring, and either rate limiting or async processing.

**2. Is "does not apply" a weak answer in the Scaling Plan?**
Not if it is justified. "Sharding does not apply because our data is small and one database is enough; we would revisit it at a size of X" shows more understanding than a copied description of sharding.

**3. Why do we need Redis sessions if there is only one container?**
You do not need them for one container. They matter once you run more than one, and they are cheap practice for it. Your Scaling Plan can explain that statelessness is the **prerequisite** for load balancing.

**4. My project idea feels too small. Is that bad?**
A small, well-designed project is better than a large, half-finished one. You are graded on architecture, tests and documentation, and the extra effort should go there. You can list "later" features as out of scope.

**5. The demo shows `502 Bad Gateway` from nginx. What does it mean?**
nginx cannot reach any app server: the app containers are not running yet, crashed, or the upstream names or ports do not match. Check `docker compose ps` and `docker compose logs web1`.

**Next up:** In **Module 13** you will prioritize your features with RICE, choose a stack with a decision process, and draft the full Scaling Plan.

---

## E. Guided Drills / Code Projects

> **This module is document-based**, with an optional hands-on demo. Each drill produces a checkable piece of your proposal.

### Lab Session Plan

| Time | Activity | Where |
|---|---|---|
| 0:00 to 1:30 | Scaling concepts and the eight segments | In class |
| 1:30 to 2:15 | **Drill 1:** nginx load-balancing demo (instructor demo; follow along if you can) | In class |
| 2:15 to 3:00 | **Drill 2:** Scaling Plan practice | In class |
| After class | **Drill 3:** Final Project Proposal and Scaling Plan template; Pre-final Exam review | After class / async |

**Lab PC tips:** the demo needs Docker. If your lab PC cannot run it, watch the instructor's demo, then run the files yourself later at home or on a machine that can run Docker. Keep your files in a flash drive or a cloud folder.

### Drill 1 (Guided): The nginx Load-Balancing Demo

**Step 1.** Create a folder `lb-demo` and add these five files with the exact contents from section B3: `lb_app.py`, `requirements.txt`, `Dockerfile`, `nginx.conf` and `docker-compose.yml`. Add a `.env` file:

```text
SECRET_KEY=any-long-random-text-here
```

**Step 2.** Start the system.

```powershell
cd lb-demo
docker compose up --build
```

**Step 3.** In a second terminal, run the six-request test (section B3) and compare with the expected pattern. You should see `web1` and `web2` **alternate** while `visits` keeps climbing.

**Step 4.** Stop one copy and test again:

```powershell
docker compose stop web1
```

Run the request loop again. **Expected:** every response says `web2`, and `visits` **continues** from where it was.

**Step 5.** Restart it and answer these in a text file `lb_notes.txt`:

1. Why does `visits` keep increasing even though different servers answer?
2. What would happen to `visits` if the session were stored in each app's memory?
3. Add the line `least_conn;` inside the `upstream` block, restart nginx (`docker compose restart nginx`), and run the test again. What is the same, and what could be different with many slow requests?
4. Why do we publish only the nginx port (8080) and not the Redis or app ports?

**Step 6.** Clean up: `docker compose down`.

**Checks:** you can explain the diagram in section B3 and what role Redis plays in making the app stateless.

### Drill 2 (Semi-Guided): Scaling Plan Practice for the Tracker

The Sari-Sari Tracker has these non-functional requirements:

| ID | Requirement |
|---|---|
| NFR-1 | Item lookup responds in under 300 ms for 95% of requests |
| NFR-2 | Supports up to 50 concurrent users |
| NFR-3 | Stock counts are always correct (no overselling) |
| NFR-4 | Failures are noticed within 5 minutes |

Fill in the table with **one short paragraph or sentence per row**. Decide for each concept whether it applies, and why. Do **not** just copy the definition.

| Concept | Applies? (Yes / No / Later) | Your reasoning (tie to an NFR) | What would you do, or what is the trigger to revisit? |
|---|---|---|---|
| Caching | | | |
| Monitoring | | | |
| Async processing | | | |
| Rate limiting | | | |
| Load balancing | | | |
| Replication | | | |
| Sharding | | | |
| CDN | | | |
| CAP theorem | | | |

**Self-check (each should be "yes"):**

- [ ] Every row names an NFR or a concrete reason.
- [ ] At least **two** rows are "No" or "Later" with a **trigger** (for example, "if users exceed 1,000").
- [ ] The CAP row says which feature needs **consistency** (stock counts) and which can accept **staleness** (item descriptions).
- [ ] The replication row mentions **replication lag** and why stock checks must use the primary.

### Drill 3 (Challenge): Final Project Proposal and Scaling Plan Template — *async*

**Requirements.** Write your proposal in `docs/proposal.md` in your final project repository, and add the Scaling Plan table to `docs/design.md` (Section 9) with all eight concepts listed.

**Acceptance criteria:**

- All 10 sections from section B10 are present.
- **Scope:** an explicit "in scope" and "out of scope" list.
- **Features:** 10 to 15 candidate features, one line each (RICE comes next module).
- **NFRs:** at least 4, measurable.
- **Concepts to implement:** exactly which 3 (or more) you plan to implement, and why.
- **Scaling Plan table:** all eight concepts present, with an "Applies?" column filled in as a **first guess** and at least **two** rows with a reasoned answer (the rest may say "to be completed in Module 13").
- Your **design document v1** (Module 10) is updated with your audit and patterns plan (Module 11).
- At least 3 commits.

**Starter for `docs/proposal.md`:**

~~~markdown
# <Project title>: Final Project Proposal

**Pitch:** <one sentence>

## 1. Problem
## 2. Users
## 3. Scope
**In scope:** ...
**Out of scope:** ...
## 4. Candidate features
1. ...
## 5. Non-functional requirements
| ID | Requirement | Why |
|---|---|---|
## 6. Stack
Flask (MVC, app factory), MySQL, SQLAlchemy + Alembic, Redis, Docker Compose, pytest
## 7. Concepts to implement (at least 3)
- Caching: ...
- Monitoring: ...
- Rate limiting or async: ...
## 8. Risks and mitigations
| Risk | Mitigation |
|---|---|
## 9. Links
Design document: docs/design.md
~~~

### Pre-Final Exam Review Checklist (Mar 15 to 17)

The exam covers **design principles, UML and ERD, patterns, and scaling concepts**. Make sure you can do each without notes:

- [ ] Explain cohesion, coupling, DRY, KISS, YAGNI and each SOLID letter, and name a smell for a given snippet.
- [ ] Draw or read a use case, class (with multiplicity), sequence and activity diagram.
- [ ] Draw an ERD, resolve an M:N, and normalize a table to 3NF.
- [ ] Explain Repository, Service layer, Strategy, Factory, Adapter, Facade, Observer, and say which pain each removes.
- [ ] Explain what an ORM does, and the N+1 problem.
- [ ] Describe vertical vs. horizontal scaling, load balancing strategies, caching layers, replication lag, sharding hotspots, CDN, async with idempotency, monitoring signals and CAP.

### Graded Deliverable: Proposal and Scaling Plan Template

| Item | Details |
|---|---|
| Output | **Final project proposal** (scope, features, design doc v1) and the **Scaling Plan template** |
| Contents | `docs/proposal.md` and the Scaling Plan table in `docs/design.md`, meeting every acceptance criterion in Drill 3 |
| Due | At the start of your **Module 13** meeting (week of Mar 22 to 24), unless your instructor sets a different time. The Pre-final Exam (Mar 15 to 17) comes before it |
| Submission | Repository URL (with file paths) on the learning platform |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Scope and realism | 25 | Clear in/out of scope; project can be finished and defended in the time available |
| Features and NFRs | 20 | 10 to 15 clear features; at least 4 measurable NFRs |
| Scaling Plan template | 25 | All eight concepts listed; at least two reasoned rows tied to NFRs |
| Concepts to implement | 10 | At least 3 chosen sensibly, including caching and monitoring |
| Design document v1 | 15 | Updated with audit, patterns and diagrams from Modules 9 to 11 |
| Clarity and Git history | 5 | Easy to read; at least 3 commits |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| nginx returns `502 Bad Gateway` | App containers not running, crashed, or wrong upstream names or ports | `docker compose ps`; `docker compose logs web1`; check that `nginx.conf` names (`web1:5000`) match the service names |
| nginx exits with `host not found in upstream "web1"` | nginx started before the service names existed, or a typo | Check service names; `depends_on` the apps; `docker compose up --build` again |
| `Bind for 0.0.0.0:8080 failed: port is already allocated` | Another program uses port 8080 | Change the left side to `"8081:80"` |
| Every response comes from `web1` | A leftover `ip_hash;` line, or only one copy is running | Remove `ip_hash;`; `docker compose ps` should list both |
| `visits` resets to 1 on alternate requests | Sessions not in Redis, or the cookie is not being kept | Use the cookie jar (`-b` and `-c` for curl, or `-WebSession`); check `SESSION_TYPE` and `REDIS_HOST` |
| Session errors or odd resets | Different `SECRET_KEY` values between copies | Use the same `SECRET_KEY` from `.env` for both |
| `ModuleNotFoundError: flask_session` in the container | Library missing from `requirements.txt` | Add `Flask-Session` and rebuild |
| Scaling Plan answers all say "Yes" | Not tied to requirements | For each row, point to an NFR, or write "No" with a trigger |
| Proposal feels too big | Scope not controlled | Cut to 6 to 8 must-have features; move the rest to out of scope |

### Stretch Goal (optional)

Run a tiny **load test** against the demo with a loop that sends 200 requests, and count how many each instance served (add `INSTANCE` into the response and tally the output). Then stop `web1` in the middle of the run and observe what nginx does. Write three sentences about what a **health check** would add.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It also serves as Pre-final Exam practice for scaling concepts.

**Question 1.** An app keeps each user's shopping cart in the memory of one web container. The team adds a second copy behind a load balancer and users report their carts "randomly emptying." What is the best fix?

- A. Add a third copy
- B. Make the app stateless by storing carts in Redis or the database, so any copy can serve any user
- C. Buy a bigger server
- D. Turn off the load balancer's health checks

**Correct Answer: B**
The cart state lives inside one copy, so a request to another copy cannot see it. C is the vertical-scaling option and would not fix this particular problem.

---

**Question 2.** Which statement about **sticky sessions** is correct?

- A. They send each client to the same server, which can hide a stateful design but causes uneven load and loses sessions if that server fails
- B. They make an app stateless
- C. They are required for round robin
- D. They store sessions in Redis

**Correct Answer: A**
Sticky sessions are a workaround for stateful apps. B is a common mix-up: stickiness does not remove the state, it only routes users to where the state sits.

---

**Question 3.** A user updates their profile, then reloads and sees the old data for a few seconds. The app reads from a read replica. What is the most likely cause?

- A. SQL injection
- B. A broken index
- C. Too many shards
- D. Replication lag: the replica had not yet received the change

**Correct Answer: D**
Replicas copy changes from the primary after a delay. B would slow queries but not show older values.

---

**Question 4.** Your team plans to shard a database that holds 50,000 rows and has 40 users. What is the best advice?

- A. Shard now to be ready
- B. Shard by first letter of the surname
- C. Do not shard yet: add indexes and caching first, and write down the trigger (for example, data size) that would make you revisit it
- D. Replace MySQL with a spreadsheet

**Correct Answer: C**
Sharding is a last resort that adds a lot of complexity. B is also a classic hotspot mistake, since some letters are far more common than others.

---

**Question 5.** (Design reasoning) For which feature is **consistency** most important during a network partition?

- A. Showing a product description
- B. Deducting stock when an item is bought
- C. Showing a "last updated" banner
- D. Displaying the number of likes on a post

**Correct Answer: B**
Overselling would break the business rule. A, B and C can tolerate slightly stale data (availability is more important).

---

**Question 6.** A background job "adds 5 to the stock" and the queue retries it after a timeout. The job may run twice. What design change makes retries safe?

- A. Make the job idempotent, for example "set the stock to the final value for this delivery ID, once," or record processed IDs
- B. Remove retries
- C. Run the job on the web thread
- D. Delete the queue

**Correct Answer: A**
Idempotent jobs give the same result whether run once or twice. B hides failures instead of handling them.

---

**Question 7.** (Short scenario) Your Scaling Plan row for **CDN** says only "CDN is a network of servers." Rewrite it as a reasoned entry for a small student-run web app with a few images and CSS files, used by 30 people on campus.

**Model Answer:** "CDN: Does not apply yet. Our static assets are small and the audience is local, so browser caching with cache headers is enough (NFR-1 is met by Redis caching of data, not by edge caching). Trigger to revisit: if we serve large images or downloads to users in many regions and origin bandwidth or latency becomes a problem; then we would put the static folder behind a CDN." A good entry says whether it applies, why, and the trigger.

---

**Question 8.** (Short scenario) A teammate proposes adding load balancing, read replicas, sharding and a message queue to a project whose only requirement is "about 20 students use it at once." Explain, in two or three sentences, what you would say.

**Model Answer:** Each added piece costs complexity and time, and the requirements do not need them. First **measure**; with 20 users, a single container with indexes and Redis caching meets the need. Write the other options in the Scaling Plan as "does not apply yet" with triggers (for example, "above 500 concurrent users, add a second container behind nginx"), which shows understanding without building what we do not need.
