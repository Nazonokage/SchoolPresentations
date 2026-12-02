# Module 13 — Planning & Scaling, Part 2: Choosing a Stack, Prioritizing with RICE

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 13 of 16 (Final term) |
| Calendar window | Week 13, Mar 22 to 24 (one meeting). Mar 18 was a local holiday, and **Holy Week starts Mar 25**, so this is the last class day before the break |
| Meetings | 1 meeting of about 3 hours |
| Meeting split | **About 60 minutes:** choosing a stack, SQL vs. NoSQL, a decision process. **About 40 minutes:** RICE. **Remaining time:** applying RICE to your proposal and starting the Scaling Plan |
| Estimated study time | About 3 hours in class + 3 hours async (Holy Week) |
| Tools needed | A text editor or spreadsheet, Python (optional, for the RICE script), your proposal from Module 12 |
| Focus of this module | **Making decisions you can defend.** You prioritize your own feature list, choose the right scope for your time, and write the first full draft of your Scaling Plan |

> This guide extends your instructor's slides for this module. If a term or a scale differs from the slides, **follow your instructor's slides**.

### Learning Objectives

By the end of this module, you will be able to:

1. **Describe** the common layers of a tech stack and **choose** one using a practical decision process.
2. **Compare** SQL and NoSQL databases and **justify** MySQL for a relational project.
3. **Calculate** a **RICE** score and use it to rank features and cut a feature list to a realistic MVP.
4. **Recognize** the limits of RICE (false precision, dependencies, must-have features).
5. **Write** a Scaling Plan draft that covers all eight system design concepts, one short, reasoned paragraph each.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Functional and non-functional requirements | Modules 1 and 10 |
| Our stack: Flask, MySQL, Redis, Docker | Modules 4 to 8 |
| Patterns, ORM trade-offs | Module 11 |
| Eight system design concepts, Scaling Plan template, your proposal | Module 12 |

### What You Will Produce

A **prioritized feature list** (RICE-scored, with an MVP cut line) and a **Scaling Plan draft** covering all eight concepts. Both go into your design document or proposal repository.

---

## B. Main Lesson

### B1. What Is a Tech Stack?

A **tech stack** is the set of technologies used to build and run an application, organized in **layers**. Choosing a stack is a **design decision** with trade-offs, not a popularity contest.

| Layer | Job | Our course stack |
|---|---|---|
| **Presentation (front end)** | What the user sees and clicks | HTML + Jinja2 templates (and a little CSS) |
| **Application (back end)** | Business logic and request handling | Python + Flask (MVC, service layer) |
| **Data** | Permanent storage | MySQL, accessed through SQLAlchemy |
| **Caching / fast store** | Speed and shared state | Redis |
| **Infrastructure and delivery** | How it runs and ships | Docker, Docker Compose, a tunnel (Module 16) |
| **Quality and operations** | Tests, monitoring, CI | `pytest`, `/health`, structured logs |

You will compare *our* stack with others, including LAMP and one more, in Module 14.

**Common mistake:** picking tools because they are fashionable and then looking for a problem to use them on.

### B2. A Practical Decision Process

When you must choose a database, framework or tool, follow these steps instead of guessing:

1. **List the requirements** that matter (functional and non-functional).
2. **List the constraints:** time, team skills, budget, hosting, deadline.
3. **Shortlist 2 or 3 options.** Not 10.
4. **Score them** against weighted criteria in a **decision matrix**.
5. **Test the riskiest assumption** with a tiny prototype ("can I run this in Docker on my laptop?").
6. **Decide and write it down** as a short record (an ADR, Module 14), including what you gave up.

A **weighted decision matrix** gives each criterion a **weight** (importance, adding to 100%) and each option a **score from 1 to 5**. The total is the sum of `weight × score`.

| Criterion | Weight | MySQL | PostgreSQL | MongoDB |
|---|---|---|---|---|
| Fit to relational data (categories, items, sales) | 30% | 5 | 5 | 2 |
| Team skills (what we already know) | 25% | 5 | 3 | 2 |
| Tooling and ORM support | 20% | 5 | 5 | 3 |
| Easy to run in Docker | 15% | 5 | 5 | 5 |
| Scaling headroom | 10% | 3 | 4 | 4 |
| **Weighted total** | 100% | **4.80** | **4.40** | **2.85** |

> **Design lens:** the matrix does not produce "the truth." It makes your **reasons visible** and lets someone challenge a weight or a score. If a tiny change of weights flips the winner, you have a close call, and you should say so.

**Common mistakes:**

- Setting the weights **after** you know which option you like.
- Choosing a technology because "the team knows it" without writing down the trade-off. Team skills are a legitimate criterion, and a weighted one.
- Skipping the prototype of the riskiest part.

### B3. SQL vs. NoSQL

| | **SQL (relational)** | **NoSQL** |
|---|---|---|
| Data model | Tables, rows, fixed columns, relationships | Several models: **key-value**, **document**, **column**, **graph** |
| Schema | Defined up front; changes through migrations | Often flexible, per document |
| Relationships | Joins and foreign keys | Usually handled by the application or by duplicating data |
| Transactions | Strong, multi-row (ACID) | Varies by product |
| Good for | Structured, related data: orders, inventory, students | Huge scale, flexible shapes, caches, graphs, logs |
| Examples | MySQL, PostgreSQL | Redis (key-value), MongoDB (document) |

**Choosing for our project.** The tracker has **categories, items and sales** with clear relationships and rules ("stock cannot be negative"). That is a **relational** fit, so MySQL stays. **Redis** is also NoSQL (key-value), used where it is strongest: speed and temporary data. Using both for different jobs is called **polyglot persistence**.

**Reasons to consider NoSQL:** very flexible or nested data, extreme write volume, graph-shaped data (friends of friends), or simple key lookups at huge scale.

> **Design lens:** "NoSQL scales better" is a half-truth. Relational databases scale a long way, and NoSQL gives up some guarantees to do it. Start with what the **data and rules** need.

### B4. Real-Life Scenarios

There is rarely one right answer. Practice **reasoning**, not memorizing:

| Scenario | Key requirements | A reasonable direction | Why (and what you give up) |
|---|---|---|---|
| **Barangay inventory tool** for 3 staff | Simple CRUD, correct stock, low cost, easy to run | Flask + MySQL + Docker | Relational rules matter; scale is small. You give up very high scale, which you do not need |
| **Live chat** with thousands of users | Real-time delivery, many small messages | A framework with strong websocket support, Redis for pub/sub, a store suited to message streams | Latency and fan-out dominate; strict relational rules matter less |
| **School portal** with grades | Correctness, audit trail, reports | A relational database with transactions | Grades must be consistent; accept stricter schemas |
| **Content website** with mostly static pages | Fast, cheap hosting, lots of reads | A static site generator plus a CDN | Simple wins; you give up dynamic features |

The "reasonable direction" is a starting point for discussion. A different team could choose differently and still be right, **if** the reasoning matches the requirements.

### B5. Prioritizing with RICE

You cannot build everything. **Prioritization** decides what goes into the **MVP** (Minimum Viable Product): the smallest version that is useful and demonstrates your design.

**RICE** is a scoring method:

```text
RICE score = (Reach × Impact × Confidence) ÷ Effort
```

| Factor | Question | Typical scale |
|---|---|---|
| **R**each | How many people will this affect in a period? | A number, such as people per week |
| **I**mpact | How much will it improve things for each person? | `3` massive, `2` high, `1` medium, `0.5` low, `0.25` minimal |
| **C**onfidence | How sure are you of your Reach and Impact estimates? | `100%` high, `80%` medium, `50%` low |
| **E**ffort | How much work will it take? | **Person-days** (or person-weeks): use one unit throughout |

**Worked example (Sari-Sari Tracker).** Reach is the number of people per week who would use the feature. Effort is in person-days. The team has a budget of **12 person-days** for the feature work on top of the basic item CRUD.

| Feature | Reach | Impact | Confidence | Effort | **RICE** |
|---|---|---|---|---|---|
| Search items | 50 | 2 | 100% | 1 | **100.00** |
| Record a sale | 50 | 3 | 90% | 4 | **33.75** |
| Low-stock report | 20 | 3 | 80% | 2 | **24.00** |
| Export to CSV | 5 | 1 | 100% | 1 | **5.00** |
| Barcode scanning | 30 | 2 | 50% | 8 | **3.75** |
| SMS low-stock alerts | 10 | 2 | 50% | 6 | **1.67** |
| Supplier management | 5 | 1 | 80% | 5 | **0.80** |

**Sorting and cutting.** Take features from the top until the effort budget is used:

| Rank | Feature | Effort | Running total | Decision |
|---|---|---|---|---|
| 1 | Search items | 1 | 1 | **MVP** |
| 2 | Record a sale | 4 | 5 | **MVP** |
| 3 | Low-stock report | 2 | 7 | **MVP** |
| 4 | Export to CSV | 1 | 8 | **MVP** |
| 5 | Barcode scanning | 8 | 16 (over 12) | Later |
| 6 | SMS low-stock alerts | 6 | 14 (over 12) | Later |
| 7 | Supplier management | 5 | 13 (over 12) | Later |

The **MVP** is search, record a sale, low-stock report and CSV export (plus the base item CRUD). Everything else moves to "later" or "out of scope" in the proposal.

You can check your arithmetic with a small script:

```python
FEATURES = [
    # name, reach, impact, confidence, effort (person-days)
    ("Search items", 50, 2, 1.00, 1),
    ("Low-stock report", 20, 3, 0.80, 2),
    ("Record a sale", 50, 3, 0.90, 4),
    ("Barcode scanning", 30, 2, 0.50, 8),
    ("Export to CSV", 5, 1, 1.00, 1),
    ("SMS low-stock alerts", 10, 2, 0.50, 6),
    ("Supplier management", 5, 1, 0.80, 5),
]
BUDGET_DAYS = 12


def rice(reach, impact, confidence, effort):
    return reach * impact * confidence / effort


scored = sorted(
    ((name, rice(r, i, c, e), e) for name, r, i, c, e in FEATURES),
    key=lambda row: row[1], reverse=True,
)
print(f"{'Feature':<22}{'RICE':>8}{'Effort':>8}")
used = 0
for name, score, effort in scored:
    take = used + effort <= BUDGET_DAYS
    if take:
        used += effort
    print(f"{name:<22}{score:>8.2f}{effort:>8}  {'MVP' if take else 'later'}")
print("Effort used:", used, "of", BUDGET_DAYS)
```

```text
Feature                   RICE  Effort
Search items            100.00       1
Record a sale            33.75       4
Low-stock report         24.00       2
Export to CSV             5.00       1
Barcode scanning          3.75       8
SMS low-stock alerts      1.67       6
Supplier management       0.80       5
Effort used: 8 of 12
```

(The real script prints `MVP` or `later` at the end of each line.)

**Limits of RICE (use judgment):**

| Limit | What it means | What to do |
|---|---|---|
| **False precision** | The numbers are estimates, so a score of 33.75 vs. 31.2 is not a real difference | Treat close scores as ties and decide by judgment |
| **Dependencies** | A high-scoring feature may need a lower-scoring one first (recording sales needs items to exist) | Move prerequisites into the MVP |
| **Must-haves** | Security, correct data and basic CRUD are required whatever their score | Add them **before** scoring |
| **Gaming** | You can inflate Reach or Confidence for a favorite feature | Ask a classmate to challenge your numbers |
| **Learning value** | Our course also needs certain features (a service layer, caching, tests) | Include the required architecture work as fixed items, not scored items |

> **Design lens:** the **course requirements** (MVC, ORM, Redis, tests, three implemented concepts) are part of your fixed MVP. RICE ranks the **extra features** around them.

**Common mistake:** giving every feature "Impact 3, Confidence 100%." Then the score only reflects effort, and tells you nothing.

### B6. Writing the Scaling Plan Draft

In Module 12 you built the table. Now write **one short paragraph (2 to 4 sentences) for each of the eight concepts**. Each paragraph must:

1. Say whether it **applies** (Yes, No, or Later).
2. **Tie to a requirement** (an NFR, or a feature).
3. Say **what you will do**, or the **trigger** that would make you revisit it.
4. Say whether you will **implement** it or **analyze** it.

**Model paragraphs for the Sari-Sari Tracker** (write your own for your project):

| Concept | Model paragraph |
|---|---|
| **Caching** (implement) | Applies. NFR-1 requires item lookups under 300 ms for 95% of requests, and items are read far more than written. We cache single-item lookups in Redis with cache-aside and a 60-second TTL, and delete the key on update so prices are never stale after a change. |
| **Monitoring** (implement) | Applies. NFR-4 requires noticing failures within five minutes. We add a `/health` endpoint that checks MySQL and Redis, JSON logs with request timing, and we review them during the demo. Alerting is out of scope, and the trigger to add it is a real deployment. |
| **Async processing** (optional) | Later. Current features finish within one request. If SMS alerts (a "later" feature) are added, sending would move to a background worker using RQ and Redis, with idempotent jobs and retries. |
| **Rate limiting** (implement) | Applies. A public tunnel exposes the app during the defense, so a fixed-window limiter in Redis returns 429 above 100 requests per minute per IP. The limiter fails open if Redis is down. |
| **Load balancing** (analyze) | Does not apply yet. NFR-2 expects 50 concurrent users, which one container handles. Because sessions live in Redis, the app is stateless, so adding a second copy behind nginx needs no code change. Trigger: sustained high CPU on one container. |
| **Replication** (analyze) | Does not apply. One MySQL meets our load. A read replica would help read-heavy reports but adds replication lag, which is unacceptable for stock checks (NFR-3), so those would still read from the primary. |
| **Sharding** (analyze) | Does not apply. Our data is expected to stay in the thousands of rows. A partition key such as `store_id` would be considered if the data reached tens of millions of rows, accepting cross-shard query complexity. |
| **CDN** (analyze) | Does not apply. Static assets are a small CSS file used by a local audience, so browser caching is enough. We would use a CDN if we served large images to users in many regions. |
| **CAP theorem** (analyze) | Stock counts need **consistency** (NFR-3), so they are read from MySQL. Item descriptions can tolerate **stale** data of up to the 60-second cache TTL, which favors availability and speed. A partition between the app and MySQL would make writes fail rather than accept wrong stock. |

Notice the pattern: **requirement, decision, trigger**. Weak paragraphs only restate definitions.

### B7. Eight System Design Concepts Thread

This module turns the template into an **argument**. By the end you should have, for each concept, a decision you can defend at your final defense:

| Concept | Decision to defend | Level |
|---|---|---|
| Caching | Which data, which TTL, how invalidated | **Implement** |
| Monitoring | Which endpoint, which logs | **Implement** |
| Rate limiting | Which limit, where stored | **Implement** (or async) |
| Async processing | Needed or not | Optional stretch |
| Load balancing, replication, sharding, CDN, CAP | Applies or not, with a trigger | **Analyze** |

---

## C. Analogies and Use Cases

### Analogies

**1. Choosing a stack is choosing a vehicle for a route.**
A tricycle is perfect for narrow barangay streets, a jeepney for a fixed route with many passengers, a van for a long trip. None is "best." The route, the number of passengers and the budget decide. A student project is a tricycle ride, and using a ferry for it would only add cost.
*Design lesson: let the requirements pick the tool.*

**2. RICE is the tindera deciding what to stock first.**
She asks: how many customers will want it (Reach), how much it helps or earns (Impact), how sure she is it will sell (Confidence), and how much money and shelf space it takes (Effort). Soft drinks and rice beat a rare imported cheese, because more people want them, she is sure of the demand, and they are cheap to stock.
*Design lesson: weigh benefit against cost, and discount what you are not sure about.*

**3. SQL vs. NoSQL is the ledger book vs. a box of receipts.**
A ledger has fixed columns (date, item, amount), so you can add, check and total it reliably. A box of receipts can hold any shape of paper, which is flexible, but totals are harder to guarantee. For the store's accounts, the ledger fits. For a pile of varied customer notes, the box might.
*Design lesson: structured, rule-heavy data likes structure; loose, varied data likes flexibility.*

### Use Cases

**1. A startup trimming its first release.** The team lists 40 features. Scoring them with RICE shows that five features deliver most of the value, and several "exciting" ones score low because they are costly and uncertain. They launch with the five and learn from real users.
*Design lesson: prioritization protects you from building the wrong things first.*

**2. A school portal selecting a database.** The IT team compares MySQL, PostgreSQL and a document database with a weighted matrix. Grades need transactions and reports, so the relational options win, and the matrix makes the reasoning easy to explain to the principal.
*Design lesson: written reasoning builds trust in a decision.*

**3. An online store planning for growth.** The Scaling Plan says: "Replication does not apply now; revisit when read traffic exceeds one database's capacity." Eighteen months later, when traffic grows, the team knows exactly which trigger fired and what to do.
*Design lesson: a good plan records the **trigger**, not just the decision.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- A **stack** is made of layers; choose it from **requirements and constraints**, not fashion.
- Follow a **decision process**: requirements, constraints, shortlist, weighted matrix, prototype, record the decision.
- **SQL** fits structured, related, rule-heavy data; **NoSQL** has several models (key-value, document, column, graph) for different needs; using both is **polyglot persistence**.
- **RICE = (Reach × Impact × Confidence) ÷ Effort.** Use one unit for effort, and a consistent scale for impact.
- RICE has limits: **false precision, dependencies, must-haves, gaming**. Use it with judgment.
- Course requirements (MVC, ORM, Redis, tests, three implemented concepts) are **fixed**; RICE ranks the rest.
- A good Scaling Plan paragraph names the **requirement, the decision and the trigger**.

### FAQs

**1. Do I have to use MySQL for my final project?**
Your project needs a relational database in a container. MySQL is the default, and PostgreSQL is acceptable if you justify it and it runs in Docker. Whichever you pick, record the reasoning (an ADR in Module 14).

**2. How do I estimate Reach and Effort when I have no real users?**
Estimate for the **test audience** you expect (for example, 20 classmates during the defense) and for realistic usage per week. Be consistent, and write your assumptions down. Lower the **Confidence** when you are unsure.

**3. What if RICE ranks my favorite feature at the bottom?**
Check your numbers honestly. If the scores are right, the feature belongs in "later." If it is truly required to explain your design (for example, it demonstrates caching), treat it as a **fixed requirement** instead of a scored feature.

**4. Is it okay to answer "does not apply" for most of the eight concepts?**
Yes, if each answer has a reason tied to a requirement and a trigger. You must still **implement at least three**: caching, monitoring and either rate limiting or async.

**5. How many features should the MVP have?**
Enough to demonstrate the whole architecture and be useful, usually **6 to 8 features** including the basic CRUD. If your effort budget is smaller, cut features before cutting tests or documentation.

**Next up:** In **Module 14** you will compare tech stacks (ours, LAMP and one more) and write your first **Architecture Decision Records**, and your repository skeleton will be due.

---

## E. Guided Drills / Code Projects

> **This module is document-based.** Each drill produces a piece of your project documentation. It is a single meeting, and **Holy Week follows**, so the last part is done async.

### Lab Session Plan

| Time | Activity | Where |
|---|---|---|
| 0:00 to 1:00 | Stacks, decision process, SQL vs. NoSQL | In class |
| 1:00 to 1:40 | **Drill 1:** RICE on the tracker's features | In class |
| 1:40 to 2:20 | **Drill 2:** weighted decision matrix | In class |
| 2:20 to 3:00 | Start **Drill 3** on your own project | In class |
| Holy Week (Mar 25 to 27) | Finish **Drill 3**; build your repo skeleton (due at Module 14) | After class / async |

**Lab PC tips:** you can do everything on paper or in a spreadsheet. The Python script is optional. Keep your documents in your Git repository, and push your work.

### Drill 1 (Guided): RICE on the Tracker's Features

**Step 1.** Copy this empty table into a text file or spreadsheet:

| Feature | Reach | Impact | Confidence | Effort (days) | RICE |
|---|---|---|---|---|---|
| Search items | 50 | 2 | 100% | 1 | ? |
| Low-stock report | 20 | 3 | 80% | 2 | ? |
| Record a sale | 50 | 3 | 90% | 4 | ? |
| Barcode scanning | 30 | 2 | 50% | 8 | ? |
| Export to CSV | 5 | 1 | 100% | 1 | ? |
| SMS low-stock alerts | 10 | 2 | 50% | 6 | ? |
| Supplier management | 5 | 1 | 80% | 5 | ? |

**Step 2.** Calculate each RICE score by hand, using confidence as a decimal (80% is `0.8`). Example for "Low-stock report": `20 × 3 × 0.8 ÷ 2 = 24`.

**Step 3.** Sort from highest to lowest, then apply the **12-day budget** from the top. Mark each row **MVP** or **later**.

**Step 4.** Verify with the script. Save the code from section B5 as `rice.py`, add the `MVP`/`later` print line, and run it:

```powershell
py rice.py
```

```bash
python3 rice.py
```

**Step 5.** Answer in two sentences each:

1. If the budget were **8 days**, which features would be cut?
2. "Record a sale" needs items to exist first. Does RICE capture that dependency? What would you do?

**Checks:** your hand calculations match the script; the MVP is search, record a sale, low-stock report and export; and you can explain why barcode scanning is "later" even though 30 people might use it.

### Drill 2 (Semi-Guided): Weighted Decision Matrix

**Goal:** choose a database for a project, with reasons.

**Part A.** Use the matrix in section B2. Change **one weight** (for example, raise "Scaling headroom" from 10% to 30% and lower "Team skills" to 5%, keeping the total at 100%). Recalculate the three totals.

```text
Total = (weight1 × score1) + (weight2 × score2) + ...
```

Questions:

1. Did the winner change? By how much did the gap shrink?
2. What does that tell you about how much to trust a decision matrix?

**Part B.** Build a matrix for **your own project** with these three options for the database: **MySQL**, **PostgreSQL** and **MongoDB**. Choose **5 criteria** that matter for *your* requirements and give each a weight (adding to 100%). Score each option from 1 to 5.

| Criterion | Weight | MySQL | PostgreSQL | MongoDB |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| **Total** | 100% | | | |

**Part C.** Write **3 sentences**: which option wins, which **criterion decided it**, and what you are **giving up** by choosing it.

**Checks:** weights add up to 100%; you can explain each score; you named a trade-off.

### Drill 3 (Challenge): Your RICE List and Scaling Plan Draft — *async over Holy Week*

**Requirements.** Update your project documents (`docs/proposal.md` and `docs/design.md`):

1. **Prioritized feature list.** Apply RICE to your candidate features from Module 12, and decide which are in the MVP.
2. **Scaling Plan draft.** One paragraph for each of the eight concepts (Section 9 of `docs/design.md`).

**Acceptance criteria:**

- A RICE table with **at least 10 features**, showing Reach, Impact, Confidence, Effort and the **calculated score**, sorted from high to low.
- A stated **effort budget** (in person-days) and a clear **MVP cut line**.
- A short list of **fixed requirements** that are not scored (basic CRUD, authentication if needed, MVC and ORM structure, Redis caching, tests, monitoring).
- A note on **at least one dependency** or must-have that overrode the RICE order.
- Your **MVP** has **6 to 8 features** (including the base CRUD) and still demonstrates caching, monitoring and one more implemented concept.
- The Scaling Plan has **all eight** concepts, each with: **Applies? (Yes/No/Later)**, a **requirement tie-in**, a **decision or trigger**, and whether you will **implement** or **analyze** it.
- At least **three** concepts are marked **Implement** (caching, monitoring, and rate limiting or async).
- At least 3 commits.

**Starter for the RICE section:**

~~~markdown
## Feature prioritization (RICE)

Effort budget: ___ person-days (excluding fixed requirements)

| # | Feature | Reach | Impact | Confidence | Effort | RICE | Decision |
|---|---|---|---|---|---|---|---|
| 1 | ... | | | | | | MVP |

**Fixed requirements (not scored):** ...
**Overrides:** ... (for example, "Feature X moved into the MVP because Feature Y depends on it")
~~~

### Graded Deliverable: Prioritized Feature List and Scaling Plan Draft

| Item | Details |
|---|---|
| Output | **Prioritized feature list** and **Scaling Plan draft** (all 8 concepts, one short paragraph each) |
| Contents | The RICE table and MVP cut in your project documents, plus the Scaling Plan section, meeting every acceptance criterion in Drill 3 |
| Due | At the start of your **Module 14** meeting (week of Mar 29 to Apr 3), unless your instructor sets a different time |
| Submission | Repository URL (with file paths) on the learning platform |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| RICE scoring | 30 | At least 10 features; correct arithmetic; consistent units; sorted |
| MVP cut and reasoning | 20 | A clear budget and cut line; fixed requirements listed; at least one justified override |
| Scaling Plan coverage | 25 | All 8 concepts, each with applies/not, requirement tie-in and decision or trigger |
| Quality of reasoning | 15 | Paragraphs argue from requirements, not definitions; at least 3 concepts marked Implement |
| Clarity and Git history | 10 | Readable tables; at least 3 commits |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| All your RICE scores look the same | Same Impact and Confidence on every row | Use the full impact scale and be honest about confidence |
| A score is far too high | Effort entered as hours in one row and days in another | Use **one** unit for every row |
| `ZeroDivisionError` in `rice.py` | Effort of `0` | Effort must be at least a small positive number such as `0.5` |
| Confidence gives a wrong score | Entered `80` instead of `0.8` in the script | Use decimals in code, and percentages only in tables |
| Matrix totals do not make sense | Weights do not add to 100% | Check the weights column |
| Every Scaling Plan row says "Yes" | Answers not tied to requirements | For each row, name the requirement it serves, or write "No" with a trigger |
| Scaling Plan paragraphs just define the concept | Copying definitions | Write requirement, decision, trigger |
| MVP is too big | Effort budget ignored | Cut from the bottom until the budget fits; keep fixed requirements |
| You cannot estimate Reach | No real users yet | Use your expected demo audience and a realistic week, and lower Confidence |

### Stretch Goal (optional)

Ask a classmate to **challenge** your top 3 and bottom 3 RICE scores. Record where they disagreed, change a number if they convinced you, and note in one paragraph what the exercise taught you about estimating.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** A feature has Reach 40, Impact 2, Confidence 50% and Effort 8 person-days. What is its RICE score?

- A. 5
- B. 10
- C. 20
- D. 80

**Correct Answer: A**
`40 × 2 × 0.5 ÷ 8 = 5`. The most common slip is using `50` instead of `0.5` for the confidence, which would give 500 and be off by a factor of 100. B (10) is what you get if you leave Confidence out (`40 × 2 ÷ 8`).

---

**Question 2.** Which weakness of RICE is shown when a high-scoring feature cannot work until a low-scoring feature exists?

- A. Gaming of Confidence
- B. False precision
- C. It ignores **dependencies**, so prerequisites must be moved into the MVP by judgment
- D. It uses too many factors

**Correct Answer: C**
RICE scores features independently, so you must account for prerequisites yourself. B is a real limit too, but it is about treating close scores as meaningful differences.

---

**Question 3.** Which data is the **strongest** fit for a relational (SQL) database?

- A. A graph of friends of friends
- B. Items, categories and sales with rules such as "stock cannot be negative" and relationships between them
- C. A temporary cache of page results
- D. Free-form notes with different fields every time

**Correct Answer: B**
Structured, related data with integrity rules is the relational sweet spot. C is better served by a key-value store such as Redis, and A by a graph database.

---

**Question 4.** In a weighted decision matrix, what must the weights add up to?

- A. 5
- B. 10
- C. 100% (or 1.0)
- D. 50%

**Correct Answer: C**
Weights are shares of importance, so they total 100%. A is the maximum score for one option, which is a different thing.

---

**Question 5.** (Design reasoning) A team picks MongoDB "because NoSQL scales better," but their data is orders, customers and products with many relationships and strict stock rules. What is the best critique?

- A. NoSQL cannot store any data
- B. They should choose whichever database has the nicest logo
- C. They should use three databases
- D. The choice is not tied to the requirements: relational data with integrity rules favors a relational database, and the scaling argument is not relevant at their size

**Correct Answer: D**
The decision should follow requirements and constraints. A is false, and C adds complexity without a reason.

---

**Question 6.** (Short scenario) Your RICE table puts "Dark mode" at the top, but "record a sale" (needed to demonstrate caching invalidation) is ranked fourth. What do you do?

**Model Answer:** Treat "record a sale" as a **fixed requirement or dependency**, because it is needed to show an architectural point, and place it in the MVP regardless of rank. Then check the "dark mode" numbers for inflated Confidence or Reach. If they hold up, it can still be in the MVP if the budget allows. Write the override in your document so the reasoning is visible.

---

**Question 7.** (Short scenario) Write a Scaling Plan paragraph for **Rate limiting** for a project exposed through a tunnel during a defense, with the requirement "stay responsive during the demo."

**Model Answer:** "Rate limiting applies. The app is reachable through a public tunnel during the defense, and NFR-2 requires staying responsive. A fixed-window limiter in Redis allows 100 requests per minute per IP and returns 429 above that. The counter lives in Redis so it works with several app copies, and it fails open if Redis is down. We implement this." A good paragraph names the requirement, the decision, and the level (implement).

---

**Question 8.** A classmate's Scaling Plan says: "Sharding applies because it is good for large systems." Which revision is best?

- A. "Sharding applies. We will shard by user ID from day one."
- B. "Sharding does not apply: our data is expected to stay under a few hundred thousand rows, so one MySQL instance is enough. Trigger to revisit: tens of millions of rows or write load beyond one server. Cost to remember: cross-shard queries and hotspots."
- C. "Sharding is not important."
- D. "See Wikipedia."

**Correct Answer: B**
It gives a decision tied to data size, a trigger, and the trade-off. A adds a major complexity with no requirement, which is the mistake the Scaling Plan is meant to catch.
