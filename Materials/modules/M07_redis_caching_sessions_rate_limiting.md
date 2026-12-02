# Module 7 — Redis: Caching, Sessions, Rate Limiting

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 7 of 16 (Midterm term) |
| Calendar window | Week 8, Feb 1 to 6 (first meeting) |
| Meetings | 1 meeting of about 3 hours. If your section meets on Saturday, Feb 6 is a holiday, so this content is compressed with Module 8 |
| Meeting split | **First 40 minutes:** Redis concepts and demo. **Remaining time:** lab (Drills 1 and 2). Drill 3 and the deliverable are **after class / async** |
| Estimated study time | About 3 hours in class + 3 hours after class |
| Tools needed | Docker Desktop, VS Code, your Module 6 Compose project, a terminal |
| Versions assumed | Redis 7 (`redis:7` image), `redis-py` 5 or newer, Flask-Session 0.8 or newer. If an install behaves differently, check the current documentation |
| Focus of this module | **Applying code in the computer lab.** One real Redis feature working inside Docker is the goal |

### Learning Objectives

By the end of this module, you will be able to:

1. **Explain** what Redis is, why it is fast, and why it is **not** the source of truth.
2. **Use** the core commands (`SET`, `GET`, `DEL`, `EXPIRE`, `TTL`, `INCR`, `HSET`, `HGET`) in `redis-cli`.
3. **Implement** **cache-aside** with a TTL and **invalidate** the cache when data changes.
4. **Compare** the freshness vs. database-load trade-off of different TTLs.
5. **Add** Redis-backed **sessions** or a **rate limiter** and explain how they keep the app stateless.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| `docker compose up`, service names as hostnames (`redis`) | Module 6 |
| A Redis container already running but unused | Module 6 |
| Reading settings with `os.environ.get(...)` | Modules 4 to 6 |
| HTTP is stateless; each request is independent | Module 4 |
| `item` rows read with parameterized SQL (`%s`) | Module 4 |
| Design trade-offs, and caching as "speed vs. staleness" | Module 1 |

### What You Will Produce

A **Redis feature working inside Docker** in your midterm project. At minimum, implement **cache-aside** for item lookup with a TTL. Add **one more** use case (sessions or rate limiting) in Drill 3. SQL stays raw and the structure stays simple, on purpose.

---

## B. Main Lesson

### B1. What Is Redis?

**Redis** is an **in-memory key-value store**. It keeps data in **RAM** instead of on disk, so reads and writes take a fraction of a millisecond. You store a **value** under a **key** and fetch it back by the same key.

| | **MySQL** | **Redis** |
|---|---|---|
| Stores | Tables with rows and relationships | Keys with values |
| Lives in | Disk (with memory caches) | RAM |
| Query style | SQL, joins, filters | Fetch by key |
| Best for | Your **permanent data** | **Fast, temporary** data |

Redis supports several **data types**:

| Type | Idea | Example |
|---|---|---|
| **String** | One value (text, number or JSON) | `item:42` → `{"name": "Bottled water"}` |
| **Hash** | A small record of fields | `item:42` → `name`, `stock` |
| **List** | Ordered values | A queue of jobs |
| **Set** | Unique values | Tags |
| **Sorted set** | Unique values with scores | A leaderboard |

> **Design lens:** Redis is **not the source of truth**. It lives in memory and can be wiped by a restart or by eviction. The **database stays authoritative**. If Redis disappears, the application must still work, only slower.

**Common mistake:** storing data in Redis that exists nowhere else, then losing it when the container restarts.

### B2. Redis Commands in `redis-cli`

Open the Redis command line inside the container:

```powershell
docker compose exec redis redis-cli
```

| Command | Meaning |
|---|---|
| `SET key value` | Store a value |
| `SET key value EX 60` | Store with a **TTL** (time to live) of 60 seconds |
| `GET key` | Read a value (`(nil)` if missing) |
| `DEL key` | Delete a key |
| `EXPIRE key 30` | Set (or reset) a TTL |
| `TTL key` | Remaining seconds (`-1` = no TTL, `-2` = key does not exist) |
| `INCR key` | Add 1 to a number (creates it as `1` if missing) |
| `HSET key field value ...` | Set fields in a hash |
| `HGET key field` / `HGETALL key` | Read one field / all fields |

A short session (the prompt is `127.0.0.1:6379>`):

```text
127.0.0.1:6379> PING
PONG
127.0.0.1:6379> SET item:1 "Canned sardines" EX 60
OK
127.0.0.1:6379> GET item:1
"Canned sardines"
127.0.0.1:6379> TTL item:1
(integer) 58
127.0.0.1:6379> DEL item:1
(integer) 1
127.0.0.1:6379> GET item:1
(nil)
127.0.0.1:6379> INCR visits
(integer) 1
127.0.0.1:6379> INCR visits
(integer) 2
127.0.0.1:6379> HSET item:42 name "Bottled water" stock 12
(integer) 2
127.0.0.1:6379> HGET item:42 name
"Bottled water"
127.0.0.1:6379> HGETALL item:42
1) "name"
2) "Bottled water"
3) "stock"
4) "12"
```

(The `TTL` number will be slightly lower than 60, depending on how fast you type.)

**Key naming rules for this course:**

- **Namespace keys** with a colon: `item:42`, `rate:172.18.0.1`, `session:...`. This avoids collisions and makes `KEYS item:*` meaningful.
- **Always set a TTL** on cache keys. A cache entry without an expiry can serve stale data forever.

**Common mistake:** using `KEYS *` on a large production database. It scans everything and blocks Redis. It is fine in a classroom; in real systems, use `SCAN`.

### B3. Redis from Flask

Add two libraries to `requirements.txt`, then rebuild the image:

```text
redis
Flask-Session
```

Connect using the **service name**:

```python
import os

import redis

r = redis.Redis(
    host=os.environ.get("REDIS_HOST", "localhost"),
    port=int(os.environ.get("REDIS_PORT", "6379")),
    decode_responses=True,       # return str instead of bytes
)

r.set("hello", "sari-sari", ex=30)
print(r.get("hello"))
```

```text
sari-sari
```

In Compose, `REDIS_HOST` is `redis` (you already set it in Module 6). On your own computer without Docker, the default `localhost` is used.

**Common mistake:** forgetting `decode_responses=True` and then getting `b'sari-sari'` (bytes) instead of text.

### B4. Use Case 1: Cache-Aside

**Cache-aside** (also called lazy loading) is the most common caching pattern:

1. **Ask Redis** for the key.
2. **Hit:** return the cached value.
3. **Miss:** read from MySQL, **store the result in Redis with a TTL**, then return it.

```mermaid
flowchart TD
    A[Request: item 42] --> B{In Redis?<br/>key item:42}
    B -- Hit --> C[Return cached JSON]
    B -- Miss --> D[Query MySQL]
    D --> E[Store in Redis with TTL 60 s]
    E --> F[Return result]
```

The code for the running example, with Redis failures handled so the page still works if Redis is down:

```python
import json

import redis

CACHE_TTL_SECONDS = 60


def cache_get(key):
    """Return a cached string, or None. Redis trouble never breaks the page."""
    try:
        return r.get(key)
    except redis.RedisError:
        return None


def cache_set(key, value, ttl=CACHE_TTL_SECONDS):
    try:
        r.set(key, value, ex=ttl)
    except redis.RedisError:
        pass


def cache_delete(key):
    try:
        r.delete(key)
    except redis.RedisError:
        pass


def get_item(item_id):
    """Cache-aside lookup. Return (item_dict_or_None, "HIT" or "MISS")."""
    key = f"item:{item_id}"
    cached = cache_get(key)
    if cached:
        return json.loads(cached), "HIT"
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM items WHERE id = %s", (item_id,))
            row = cursor.fetchone()
    finally:
        conn.close()
    if row is not None:
        cache_set(key, json.dumps(row, default=str))
    return row, "MISS"
```

Notes on this code:

- Redis stores strings, so the row (a dictionary) is converted with `json.dumps`. `default=str` converts values JSON cannot handle (such as `Decimal` prices) into text.
- We **do not cache a missing item** (`None`), to keep the example simple. (Real systems sometimes cache "not found" for a few seconds.)
- The key is `item:<id>` (namespaced), and `ex=60` sets the TTL.
- The helper functions swallow `RedisError`, so a Redis outage becomes a **slower page**, not a crash.

A route that shows whether the cache was used:

```python
from flask import abort, jsonify


@app.route("/api/items/<int:item_id>")
def api_item(item_id):
    item, source = get_item(item_id)
    if item is None:
        abort(404)
    response = jsonify(item)
    response.headers["X-Cache"] = source
    return response
```

**Common mistakes:**

- Forgetting the TTL (`ex=...`). The cache never refreshes.
- Caching a value but never **invalidating** it when the data changes (next section).

### B5. Cache Invalidation and TTL Trade-offs

> "There are only two hard things in computer science: cache invalidation and naming things."

**Invalidation** means making sure users do not see old data after it changes. Two tools:

| Strategy | How | Pros | Cons |
|---|---|---|---|
| **TTL expiry** | Let the key expire by itself | Simple, safe fallback | Data can be stale until it expires |
| **Delete on write** | `DEL item:42` when the item is updated or deleted | Fresh data immediately | You must remember to do it everywhere you write |

Use **both**: delete the key when you update or delete, and keep a TTL as a safety net.

```python
# inside edit_item(), right after conn.commit():
cache_delete(f"item:{item_id}")

# inside delete_item(), right after conn.commit():
cache_delete(f"item:{item_id}")
```

**Choosing the TTL is a trade-off:**

| TTL | Data freshness | Database load |
|---|---|---|
| Short (5 seconds) | Fresher | More queries reach MySQL |
| Long (10 minutes) | Possibly stale | Fewer queries reach MySQL |

> **Design lens (CAP preview):** a cache is a **copy** of the truth. For a moment after an update, the copy and the database may disagree. Choosing a TTL is choosing how much **staleness** you can accept in exchange for **speed**. You will connect this to the CAP theorem in Module 12.

**Common mistake:** deleting the cache in one route but forgetting another route that writes the same data. Module 9 calls this "shotgun surgery" (one change touches many places), and you will audit your own code for it.

### B6. Use Case 2: Sessions in Redis

HTTP is **stateless**, so websites use **sessions** to remember a user between requests. By default, Flask stores the session in a **signed cookie** in the browser. A server-side session stores the data in **Redis** and gives the browser only a session ID.

Why Redis sessions? If you later run **two copies** of your app behind a load balancer (Module 12), a user's second request might reach a different copy. With the session in Redis, **every copy sees the same session**, so the app stays **stateless**.

```python
import redis
from flask_session import Session

app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")
app.config["SESSION_TYPE"] = "redis"
app.config["SESSION_REDIS"] = redis.Redis(
    host=REDIS_HOST, port=REDIS_PORT          # no decode_responses here
)
Session(app)
```

Then use `session` like a dictionary:

```python
from flask import session


@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    if search:
        session["last_search"] = search     # stored in Redis
    ...
    return render_template("index.html", items=items, search=search,
                           last_search=session.get("last_search"))
```

In `index.html`, show it:

```html
{% if last_search %}<p>Last search: <em>{{ last_search }}</em></p>{% endif %}
```

Check Redis to see the session key (keys start with `session:`):

```text
127.0.0.1:6379> KEYS session:*
1) "session:YMiUuoDC1lsCXRADkcAicXcGd5BCCJ0zJNTcAR0W6X8"
```

> The session uses its **own** Redis client **without** `decode_responses`, because the library stores binary data. Mixing the settings is a common source of errors.

**Common mistakes:**

- Storing large or sensitive data in a session. Keep sessions small.
- Forgetting `SECRET_KEY`. Never hard-code a real secret; read it from `.env`.

### B7. Use Case 3: Rate Limiting (Fixed Window)

A **rate limiter** protects your app from being flooded by too many requests (accidental loops, bots, attackers). The simplest version is a **fixed window**: count requests per client per time window.

```mermaid
flowchart TD
    A[Request arrives] --> B[INCR rate:client-ip]
    B --> C[EXPIRE 60 s, only if no TTL yet]
    C --> D{count > limit?}
    D -- No --> E[Handle request]
    D -- Yes --> F[Return 429 Too Many Requests]
```

```python
RATE_LIMIT = int(os.environ.get("RATE_LIMIT", "100"))
RATE_WINDOW_SECONDS = 60


@app.before_request
def rate_limit():
    """Fixed-window rate limit: RATE_LIMIT requests per window per IP."""
    if request.endpoint == "static":
        return
    key = f"rate:{request.remote_addr}"
    try:
        count = r.incr(key)
        r.expire(key, RATE_WINDOW_SECONDS, nx=True)   # set TTL only if none
    except redis.RedisError:
        return                                        # Redis down: allow
    if count > RATE_LIMIT:
        abort(429)
```

How it works: the **first** request creates `rate:<ip>` with value `1` and starts a 60-second TTL (`nx=True` means "only if no TTL exists yet"). Each next request increases the counter. When the count passes the limit, the app answers **429 Too Many Requests**. After 60 seconds the key expires and counting restarts.

| Design choice | Why |
|---|---|
| Key has the IP in it (`rate:<ip>`) | Each client has its own counter |
| `EXPIRE ... NX` | The window starts at the first request and is never extended by later ones |
| `except RedisError: return` | **Fail open**: if Redis is down, allow traffic instead of blocking everyone |
| Return `429` | The correct HTTP status for "too many requests" |

**Known weakness of fixed windows:** a client can send 100 requests at the end of one window and 100 more at the start of the next, so 200 in a very short time. Better algorithms exist (sliding window, token bucket), and you only need to know that the weakness exists.

> **A simpler version, as you may see elsewhere:** `count = r.incr(key)`, then `if count == 1: r.expire(key, 60)`. It works, but if your app crashes between those two lines, the key is left **without a TTL** and that client is blocked forever. Using `EXPIRE ... NX` avoids this.

**Common mistakes:**

- Behind Docker, every request may appear to come from the **same internal IP**, so the limit applies to everyone together. For a single-user classroom demo, that is fine. Behind a real proxy you would read the forwarded address (Module 12).
- Setting the limit so low that your own normal use hits it. For the demo, set `RATE_LIMIT=5` in `.env`, then reset to `100`.

### B8. Redis Persistence and Limits

By default, Redis keeps data in memory. It **can** write snapshots to disk, but you should plan as if memory data can be lost. That is why the database stays authoritative.

- A restart of the Redis container may clear your cache. That is fine: the next request is a cache miss and refills it.
- Redis memory is limited. When it is full, it may **evict** (remove) keys. Another reason every cache key needs a TTL and can be rebuilt.

### B9. Eight System Design Concepts Thread

This module **implements** three of the eight concepts:

| Concept | What you do here | Level |
|---|---|---|
| **Caching** | Redis cache-aside with TTL | **Implement** |
| **Rate limiting** (part of statelessness) | Redis counter with expiry | **Implement** (counts toward your required three) |
| **Sessions in Redis** | Keeps the app stateless; prepares load balancing | **Implement** (supports the load-balancing demo in Module 12) |
| **CAP / staleness** | Discuss TTL vs. freshness | Analyze (Module 12) |

You must implement **at least three** concepts in the final project. Caching and rate limiting here are your first two, and monitoring in Module 15 is the third.

---

## C. Analogies and Use Cases

### Analogies

**1. Cache-aside is a sari-sari store keeping the most-asked items on the counter.**
When customers keep asking for "Lucky Me" noodles, the tindera puts a few on the counter (cache) instead of walking to the back storeroom (database) every time. If she runs out on the counter, she goes to the storeroom, brings extra, and puts them on the counter. If prices change, she must update the label on the counter, or customers pay the old price. That is **invalidation**.
*Design lesson: keep frequently used data close, but have a plan for when it changes.*

**2. A TTL is the "best before" date on the pandesal.**
Fresh in the morning, but you throw it out by evening so nobody eats stale bread. A short date means fresher food but more baking; a long date means less baking but a risk of old bread.
*Design lesson: TTL is the dial between freshness and workload.*

**3. A rate limiter is the number-queue at the palengke fish stall.**
One customer may buy only so many kilos per minute so that everyone gets a turn. If one person tries to grab everything, the vendor says "wait, may pila pa" (that is a 429).
*Design lesson: limits protect shared resources from a single heavy user.*

### Use Cases

**1. Online store product pages.** Millions of shoppers view the same popular products, which change rarely. A cache serves the product page from memory, so the database handles checkout and orders instead.
*Design lesson: cache **read-heavy, rarely changing** data first.*

**2. Ride-hailing driver locations.** The app caches nearby driver positions for a few seconds. Perfect freshness is not required, but a slow screen is not acceptable.
*Design lesson: accept slightly stale data when speed matters more than exactness.*

**3. School portal on enrollment day.** Hundreds of students refresh the same page. A rate limiter stops a few users (or a buggy script) from using up all the server capacity, and Redis sessions let the school add a second server without logging everyone out.
*Design lesson: protect the system for everyone, and keep servers stateless so they can be duplicated.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- **Redis** is an in-memory key-value store: very fast, great for temporary data, **not** the source of truth.
- Namespace keys (`item:42`) and **always set a TTL** on cache keys.
- **Cache-aside:** check Redis, on a miss read MySQL, store with a TTL, then return.
- **Invalidate** by deleting the key on update or delete, and keep the TTL as a safety net.
- A shorter TTL means **fresher** data and **more** database load; a longer TTL means the opposite.
- **Sessions in Redis** keep the app stateless so several copies can serve the same user.
- A **fixed-window rate limiter** uses `INCR` and `EXPIRE`; return **429** when the limit is passed.
- The application must still work (slower) if Redis is unavailable.

### FAQs

**1. If Redis is so fast, why not store everything in it?**
Redis lives in RAM, which is smaller and more expensive than disk, and data can be lost on restart. It also cannot do joins or complex queries. It is a fast helper, and the database is the permanent record.

**2. My page shows old data after I edited an item. What did I miss?**
Most likely you did not delete the cached key after the update (`cache_delete(f"item:{item_id}")`). Until the TTL runs out, the cache keeps serving the old copy. Check every route that changes items.

**3. I get `redis.exceptions.ConnectionError: Error -2 connecting to localhost:6379`. What is wrong?**
Your app is using `localhost`, but inside the container Redis is at the service name `redis`. Set `REDIS_HOST: redis` for the `web` service and rebuild.

**4. Why do I see bytes like `b'...'` instead of text?**
The Redis client was created without `decode_responses=True`. Add it for your cache client (but not for the Flask-Session client).

**5. After adding Flask-Session I get `ModuleNotFoundError: No module named 'redis'` (or `flask_session`) in Docker.**
The libraries were installed on your computer but not in the image. Add them to `requirements.txt` and run `docker compose up --build`.

**Next up:** In **Module 8** you will assemble everything into the midterm project, rehearse a live demo from a fresh clone, and write your first list of "pain points."

---

## E. Guided Drills / Code Projects

> **This module is lab-first.** Work in your Module 6 project (the one that runs with `docker compose up`).

### Lab Session Plan

| Time | Activity | Where |
|---|---|---|
| 0:00 to 0:40 | Demo: `redis-cli`, cache-aside, TTL | In class |
| 0:40 to 1:20 | **Drill 1:** Redis commands in `redis-cli` | In class (lab) |
| 1:20 to 2:50 | **Drill 2:** cache-aside for item lookup | In class (lab) |
| 2:50 to 3:00 | Commit your work | In class (lab) |
| After class | **Drill 3:** a second Redis use case; README; deliverable | After class / async |

**Lab PC tips:** after changing `requirements.txt`, run `docker compose up --build` (not just `up`); keep passwords out of Git; do not leave containers running on a shared PC (`docker compose down` when you leave).

### Drill 1 (Guided): Redis Commands in `redis-cli` — *in class*

**Step 1.** Start the system and open `redis-cli`.

```powershell
docker compose up -d
docker compose exec redis redis-cli
```

**Step 2.** Run each command and compare with the session in section B2.

1. `PING`, then `SET item:1 "Canned sardines" EX 60`, then `GET item:1`.
2. `TTL item:1`. Wait 10 seconds and run `TTL item:1` again. Write down both numbers.
3. `DEL item:1`, then `GET item:1`. What does Redis return?
4. `INCR visits` three times. What is the final value?
5. `HSET item:42 name "Bottled water" stock 12`, then `HGETALL item:42`.
6. `SET temp 1 EX 5`, wait 6 seconds, then `GET temp`. What happened, and why?

**Step 3.** Type `exit` to leave `redis-cli`.

**Checks:** you can explain what `TTL` returns for a key that does not exist (`-2`) and for a key without expiry (`-1`).

### Drill 2 (Semi-Guided): Cache-Aside for Item Lookup — *in class*

**Goal:** a route `/api/items/<id>` that reads from Redis first and reports `X-Cache: HIT` or `MISS`.

**Part A: prepare.**

1. Add `redis` and `Flask-Session` to `requirements.txt` (on separate lines). Add `import json` and `import redis` to `app.py` if not there.
2. In `app.py`, create the Redis client from section B3, using `REDIS_HOST`.
3. Add the helper functions `cache_get`, `cache_set` and `cache_delete` from section B4.

**Part B: write `get_item`.** Fill in the missing parts of this starter:

```python
CACHE_TTL_SECONDS = 60


def get_item(item_id):
    """Cache-aside lookup. Return (item_dict_or_None, "HIT" or "MISS")."""
    key = f"item:{item_id}"
    cached = cache_get(key)
    if cached:
        # TODO: return the item (use json.loads) and the text "HIT"
        ...
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            # TODO: SELECT * FROM items WHERE id = %s   (parameterized!)
            ...
            row = cursor.fetchone()
    finally:
        conn.close()
    if row is not None:
        # TODO: store json.dumps(row, default=str) with cache_set
        ...
    return row, "MISS"
```

**Part C: add the route** from section B4 (`api_item`), and **invalidate** in your edit and delete routes (section B5).

**Part D: rebuild and test.**

```powershell
docker compose up --build -d
curl.exe -i http://localhost:5000/api/items/1
curl.exe -i http://localhost:5000/api/items/1
```

(`curl.exe` is used in PowerShell because plain `curl` is an alias for another command. On macOS/Linux, use `curl`.)

**Expected output (first request; some headers omitted):**

```text
HTTP/1.1 200 OK
Server: gunicorn
Content-Type: application/json
X-Cache: MISS

{"category_id":1,"id":1,"name":"Canned sardines","price":"25.00","stock":6}
```

The **second** request returns the same body with `X-Cache: HIT`.

**Part E: prove invalidation works.**

1. Request `/api/items/1` until you see `HIT`.
2. Edit item 1 in the browser (change the price) and save.
3. Request `/api/items/1` again. Expected: `X-Cache: MISS`, with the **new** price.
4. In `redis-cli`, run `TTL item:1` right after a miss. It should be close to `60`.

**Checks:** the first call is a MISS and the second a HIT; the key `item:1` exists with a TTL; editing deletes it; and stopping the Redis container (`docker compose stop redis`) still lets the API return data (always MISS), because Redis trouble does not break the page. Start it again with `docker compose start redis`.

### Drill 3 (Challenge): Add a Second Redis Use Case — *after class*

**Requirements.** Choose **one** of the options and implement it in your project:

- **Option A: Sessions.** Store the user's last search in a Redis-backed session and show it on the list page.
- **Option B: Rate limiting.** Add the fixed-window limiter from section B7.

**Acceptance criteria (Option A):**

- The session ID cookie exists in the browser and a key beginning with `session:` appears in Redis.
- After `docker compose restart web`, the "Last search" text **is still shown** (because the session lives in Redis, not in the container).
- `SECRET_KEY` comes from `.env`, not from the code.

**Acceptance criteria (Option B):**

- With `RATE_LIMIT=5` (set in `.env` and passed to the web service), the 6th request in a minute returns **429**, and requests work again after the window passes.
- The limit and window are **named constants** or environment variables, not magic numbers.
- Static files are not counted.
- If Redis is stopped, the app still serves pages (fail open).

To pass `RATE_LIMIT` through Compose, add this line under the `web` service's `environment:` and set the value in `.env`:

```yaml
      RATE_LIMIT: ${RATE_LIMIT:-100}
```

(`${RATE_LIMIT:-100}` means "use `RATE_LIMIT` from `.env`, or `100` if it is not set.")

A quick way to see the limiter work (the first requests succeed, then 429 appears). Expected pattern with `RATE_LIMIT=5` after a fresh start:

```text
200 200 200 200 200 429 429
```

```powershell
1..7 | ForEach-Object { curl.exe -s -o NUL -w "%{http_code} " http://localhost:5000/ }
```

```bash
for i in 1 2 3 4 5 6 7; do curl -s -o /dev/null -w "%{http_code} " http://localhost:5000/; done
```

(If you made other requests during the same minute, the 429 may start earlier.)

**Write in your README (4 to 6 sentences):** which TTL you chose and why; what staleness your users would experience; and what happens if Redis is down.

### Graded Deliverable: Redis Feature Inside Docker

| Item | Details |
|---|---|
| Output | **Redis feature working inside Docker** |
| Contents | Repository with updated `app.py`, `requirements.txt`, `docker-compose.yml`, `.env.example` (with any new variables such as `RATE_LIMIT`) and an updated README section "Redis" |
| Due | At your **Module 8** project meeting (Feb 1 to 6 week), unless your instructor sets a different time |
| Submission | Repository URL on the learning platform; be ready to show `X-Cache: MISS` then `HIT`, and the extra use case |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Cache-aside implemented correctly | 30 | Hit/miss behaviour correct; namespaced key; **TTL set**; JSON conversion handled |
| Invalidation | 15 | Cache deleted on edit and delete; stale data shown to nobody |
| Second use case (session or rate limiter) | 25 | Meets all acceptance criteria for your option |
| Resilience and configuration | 10 | App works with Redis stopped; Redis host and secrets come from environment variables; `.env.example` updated |
| Runs from `docker compose up` | 10 | Works after a fresh clone and `.env` copy |
| README reflection | 10 | TTL choice, staleness and Redis-down behaviour explained clearly |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `redis.exceptions.ConnectionError ... localhost:6379` | App uses `localhost` instead of the service name | Set `REDIS_HOST: redis` in Compose; rebuild |
| `ModuleNotFoundError: No module named 'redis'` / `'flask_session'` | Library not in `requirements.txt` or the image is old | Add it and run `docker compose up --build` |
| Output shows `b'...'` bytes | Cache client missing `decode_responses=True` | Add it to the cache client only |
| Session errors such as unicode or decode errors | The session client was created with `decode_responses=True` | Use a separate Redis client **without** it for `SESSION_REDIS` |
| `RuntimeError: The session is unavailable because no secret key was set` | `SECRET_KEY` missing | Set `app.secret_key` (from `SECRET_KEY` in `.env`) |
| `TypeError: Object of type Decimal is not JSON serializable` | `json.dumps` cannot handle `Decimal` | Use `json.dumps(row, default=str)` |
| Always MISS, never HIT | Key differs between calls, TTL too short, or `cache_set` is not reached | Print the key; run `GET item:1` in `redis-cli`; check `ex=` value |
| Old data after editing | Cache not deleted on write | Call `cache_delete(f"item:{item_id}")` after `commit()` |
| Everything returns 429 right away | Limit too low, or a leftover `rate:` key | Raise `RATE_LIMIT`; delete keys with `DEL rate:<ip>`; wait for the window to expire |
| `ReadOnlyError` or `LOADING` errors from Redis | Redis is starting or restarting | Wait a few seconds and retry; check `docker compose logs redis` |

### Stretch Goal (optional)

Add a **second cached route** for the **item list** (key `items:all`, TTL 30 seconds) and invalidate it on add, edit and delete. Then count in your README how many places must remember to delete the key. This pain is a preview of why a **service layer** (Module 11) is useful.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** In cache-aside, what happens on a **cache miss**?

- A. The app returns an error
- B. The app deletes the key from Redis
- C. The app reads from the database, stores the result in Redis (with a TTL), then returns it
- D. The app waits until another user fills the cache

**Correct Answer: C**
A miss means "not in the cache yet," so the app loads from the source of truth and fills the cache for next time. A is wrong because a miss is a normal event, not a failure.

---

**Question 2.** What does this code do?

```python
count = r.incr(f"rate:{ip}")
r.expire(f"rate:{ip}", 60, nx=True)
if count > 100:
    abort(429)
```

- A. Blocks an IP forever after 100 requests
- B. Counts requests per IP and returns 429 once an IP passes 100 requests in a 60-second window
- C. Caches the response for 100 seconds
- D. Counts all visitors together in a single counter

**Correct Answer: B**
`INCR` counts, `EXPIRE ... NX` starts the 60-second window on the first request, and the `if` returns 429 over the limit. A is wrong because the key expires after the window.

---

**Question 3.** Which key name follows this course's conventions?

- A. `item:42`
- B. `42`
- C. `Item 42!`
- D. `cache_data_for_the_item_whose_id_is_42_and_it_never_expires`

**Correct Answer: A**
Namespaced keys such as `item:42` prevent collisions and are readable. D is long and shows the other usual problem, because a cache key should always have a TTL.

---

**Question 4.** Your item price changes from 25.00 to 27.00 in MySQL, but users still see 25.00 for up to a minute. You use a 60-second TTL and you did not delete the key on update. What is the best fix with the least downside?

- A. Remove the TTL so the cache is permanent
- B. Disable Redis completely
- C. Reduce the TTL to 1 second for all keys
- D. Delete the cached key right after the database update (and keep the TTL as a safety net)

**Correct Answer: D**
Delete-on-write gives immediate freshness and the TTL covers cases you missed. A makes the staleness permanent, and C throws away most of the benefit of caching.

---

**Question 5.** (Design reasoning) Why is it a good design for the helper `cache_get` to catch `redis.RedisError` and return `None` instead of letting the exception reach the user?

- A. Because Redis errors are always harmless
- B. Because Python requires every function to catch errors
- C. Because Redis is only an accelerator, not the source of truth, so if it fails the app should fall back to the database and keep working
- D. Because it makes the cache faster

**Correct Answer: C**
The database holds the real data, so a Redis outage should only make the app slower. A is wrong: errors still matter and should be logged, but they should not take the page down.

---

**Question 6.** (Short scenario) A classmate reduced the cache TTL from 60 seconds to 2 seconds "so data is always fresh." Their database CPU usage doubles. Explain what happened and how you would decide on a good TTL.

**Model Answer:** With a 2-second TTL, most requests miss the cache and go to MySQL, so the cache saves little work and the database load rises. The right TTL depends on how stale the data may be: product prices might tolerate 30 to 60 seconds, but stock counts at checkout may not. Choose the **longest TTL that users can accept** and add delete-on-write for data that must be fresh immediately.

---

**Question 7.** (Short scenario) You run two web containers behind a load balancer. Each container keeps its sessions in its own memory. Users report being "logged out" at random. Another team stores sessions in Redis and has no such problem. What is the cause, and what is the fix?

**Model Answer:** A session stored in one container's memory exists only in that container. When the load balancer sends the next request to the other copy, that copy has never seen the session, so the user looks logged out. Storing sessions in **Redis**, which both containers share, makes the app **stateless**: any container can serve any user because the session lives in a shared place. (Cookie-based sessions can also work across copies, but only if every copy uses the same `SECRET_KEY`.)
