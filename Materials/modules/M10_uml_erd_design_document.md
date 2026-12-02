# Module 10 — UML and ERD; Design Document

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 10 of 16 (Pre-final term) |
| Calendar window | Week 10, Feb 22 to 27 |
| Meetings | 2 meetings of about 3 hours each |
| Meeting split | **Meeting 1:** UML (use case, class, sequence, activity). **Meeting 2:** ERD, normalization, the design document |
| Estimated study time | About 6 hours in class + 4 hours after class |
| Tools needed | VS Code, Git and GitHub. For diagrams: **Mermaid** (diagrams written as text; GitHub renders them). Optional: draw.io or PlantUML |
| Focus of this module | **Designing before building.** You model the tracker (instructor's example), then model **your own final project idea** |

### Learning Objectives

By the end of this module, you will be able to:

1. **Draw** a use case diagram, a class diagram, a sequence diagram and an activity diagram, and **explain** what question each one answers.
2. **Read** and **write** class relationships (association, aggregation, composition, inheritance, dependency) with multiplicity.
3. **Design** an ERD with primary keys, foreign keys and correct cardinality, and **resolve** a many-to-many relationship with a junction table.
4. **Normalize** a table to 1NF, 2NF and 3NF, and **explain** when denormalizing is acceptable.
5. **Write** a design document with purpose, requirements, architecture, data model, key sequences and an ADR list.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Functional vs. non-functional requirements; the SDLC | Module 1 |
| Classes, relationships (inheritance vs. composition) | Module 2 |
| Primary keys, foreign keys, `JOIN`, the `categories` / `items` schema | Module 4 |
| MVC roles | Module 4 |
| Redis cache-aside flow | Module 7 |
| Cohesion, coupling, SOLID, your audit | Module 9 |

### What You Will Produce

A **draft design document** for your **final project idea**, saved as `docs/design.md` in a Git repository, containing UML diagrams, an ERD, requirements, and an ADR list. (The Sari-Sari Inventory Tracker is the instructor's worked example. Choose your own topic.)

---

## B. Main Lesson

### B1. Why Model Before You Build?

A **model** is a simplified picture of a system that shows what matters and hides the rest. Architects draw plans before pouring concrete, because changing a drawing costs minutes and changing a wall costs days. Software design works the same way.

**UML** (Unified Modeling Language) is a standard set of diagrams for software. Each diagram answers a **different question**:

| Diagram | Question it answers | Used for |
|---|---|---|
| **Use case** | *Who* uses the system, and *what* can they do? | Scope and requirements |
| **Class** | What are the *things* in the system, and how are they related? | Code structure |
| **Sequence** | In what *order* do the parts talk to each other for one scenario? | Flows, such as a cached lookup |
| **Activity** | What are the *steps and decisions* in a workflow? | Business processes |
| **ERD** (not UML, but related) | How is the *data* stored in tables? | Database design |

> **Design lens:** a diagram is **not** documentation for its own sake. It is a thinking tool. If drawing it reveals a missing step or a confusing relationship, the diagram has already paid for itself.

**Common mistake:** drawing every detail. A useful diagram answers **one question** at the **right level of detail** and is readable on one screen.

### B2. Tools: Diagrams as Text

| Tool | What it is | Good for |
|---|---|---|
| **Mermaid** | Diagrams written as text in a Markdown code block; GitHub draws them | Diagrams that live in Git and show changes in commits |
| **PlantUML** | Text-based, with the standard UML notation, including a true use case diagram | Formal UML |
| **draw.io** | A drag-and-drop diagram editor; export as PNG or SVG | Free-form drawing, when you prefer clicking |

We use **Mermaid** in this module, because it needs no installation and works in `.md` files. A Mermaid block looks like this:

````text
```mermaid
flowchart LR
    A[Start] --> B[End]
```
````

- On **GitHub**, the diagram is drawn automatically when you view the file.
- In **VS Code**, the built-in Markdown preview may not draw Mermaid. Install a Mermaid-capable Markdown preview extension from the Extensions panel, or push to GitHub to see it.

> Mermaid has **no native use case diagram**, so we draw use cases with a `flowchart` (rounded shapes for use cases, a box for the system boundary). PlantUML or draw.io give you the standard stick-figure notation if your instructor requires it.

### B3. Use Case Diagram

A **use case diagram** shows **actors** (who), **use cases** (what they can do), and the **system boundary** (what is inside the system).

- **Actor:** a person or external system that interacts with the system (the Store Owner, the Cashier).
- **Use case:** one goal an actor wants to achieve (Record a sale).
- **System boundary:** the box around the use cases that your system provides.
- **Include:** one use case always uses another ("Record sale" always includes "Check stock").
- **Extend:** an optional extra behavior ("Restock item" may extend "View low-stock report").

```mermaid
flowchart LR
    owner([Store Owner])
    cashier([Cashier])
    subgraph SYS[Sari-Sari Inventory Tracker]
        uc1([Manage items])
        uc2([Search items])
        uc3([Record sale])
        uc4([Check stock])
        uc5([View low-stock report])
        uc6([Restock item])
    end
    owner --- uc1
    owner --- uc5
    owner --- uc6
    cashier --- uc2
    cashier --- uc3
    uc3 -.->|"include"| uc4
    uc6 -.->|"extend"| uc5
```

Write each important use case as a short **specification**, so it can be tested later:

| Field | Content |
|---|---|
| **Name** | Record sale |
| **Actor** | Cashier |
| **Precondition** | The item exists and the cashier is logged in |
| **Main flow** | 1. Cashier enters the item and quantity. 2. System checks stock. 3. System reduces stock and saves the sale. 4. System shows the total. |
| **Alternate flow** | 2a. Not enough stock: the system shows how many are left and does not save the sale. |
| **Postcondition** | Stock is reduced and the sale is recorded |

**Common mistakes:**

- Naming use cases after screens ("Item page") instead of goals ("Manage items").
- Putting technology in the diagram (Redis, MySQL). Use cases show **what users want**, not how the system works.

### B4. Class Diagram

A **class diagram** shows classes, their **attributes** and **methods**, and the **relationships** between them.

Each class is a box with three parts: **name**, **attributes**, **methods**. A `+` means public and a `-` means private.

| Relationship | Meaning | Mermaid symbol | Example |
|---|---|---|---|
| **Association** | One class knows about another | `-->` | A `Sale` refers to an `Item` |
| **Aggregation** | "has-a"; the parts can live on without the whole | `o--` | A `Category` groups `Item`s (an item survives if you rename the category) |
| **Composition** | "owns-a"; the parts die with the whole | `*--` | An `Order` owns its `OrderLine`s |
| **Inheritance** | "is-a" | `<|--` | `PerishableItem` is an `Item` |
| **Dependency** | One class **uses** another temporarily | `..>` | `ItemService` uses `ItemRepository` |

**Multiplicity** states how many objects take part: `1` (exactly one), `0..1` (zero or one), `0..*` (zero or many), `1..*` (one or many).

```mermaid
classDiagram
    class Category {
        +int id
        +str name
    }
    class Item {
        +int id
        +str name
        +Decimal price
        +int stock
        +is_low(limit) bool
    }
    class PerishableItem {
        +date expires
    }
    class Sale {
        +int id
        +int quantity
        +datetime sold_at
    }
    class ItemRepository {
        <<interface>>
        +get(item_id) Item
        +save(item)
    }
    class ItemCache {
        <<interface>>
        +get(key)
        +set(key, value, ttl)
    }
    class ItemService {
        +get_item(item_id) Item
        +restock(item_id, quantity)
    }
    Category "1" o-- "0..*" Item : groups
    Sale "0..*" --> "1" Item : sells
    Item <|-- PerishableItem
    ItemService ..> ItemRepository : uses
    ItemService ..> ItemCache : uses
```

Read it aloud: *"A category groups zero or many items. Each sale refers to exactly one item. A perishable item is an item. The service depends on a repository and a cache."*

> **Design lens:** the arrows from `ItemService` point at **interfaces** (`<<interface>>`), not at concrete MySQL or Redis classes. That is **Dependency Inversion** (Module 9) drawn as a picture. You will build these in Modules 11 and 15.

**Common mistakes:**

- Drawing **every** class and method. Show the classes that matter for the question you are answering.
- Mixing up aggregation and composition. Ask: *"If the whole is deleted, should the parts disappear?"* Yes means composition.
- Reversing arrows. The arrow points **from the class that knows or uses** to the class **being known or used**.

### B5. Sequence Diagram

A **sequence diagram** shows how objects exchange messages **over time** for **one scenario**. Time runs **top to bottom**. Each participant has a vertical **lifeline**. Solid arrows are calls; dashed arrows are returns. An `alt` box shows alternatives (if/else).

Our cached lookup from Module 7, as a picture:

```mermaid
sequenceDiagram
    participant U as Browser
    participant C as Controller
    participant S as Service
    participant R as Redis
    participant D as MySQL
    U->>C: GET /items/42
    C->>S: get_item(42)
    S->>R: GET item:42
    alt cache hit
        R-->>S: JSON
    else cache miss
        R-->>S: nil
        S->>D: SELECT ... WHERE id = 42
        D-->>S: row
        S->>R: SET item:42 with TTL 60s
    end
    S-->>C: item
    C-->>U: 200 HTML page
```

What this single picture tells a new teammate:

- The controller never talks to MySQL or Redis directly; it talks to the service.
- The database is only queried on a cache miss.
- The TTL is applied when the cache is filled.

**Common mistake:** putting several scenarios into one diagram. Draw one for the **happy path** and a separate one for a failure (for example, Redis is down).

### B6. Activity Diagram

An **activity diagram** is a flowchart for a **workflow**: steps, **decisions** and **parallel** actions. Mermaid draws it with a `flowchart`.

```mermaid
flowchart TD
    start([Start]) --> a[Cashier enters item and quantity]
    a --> b{Item exists?}
    b -- No --> c[Show item not found]
    b -- Yes --> d{Enough stock?}
    d -- No --> e[Show how many are left]
    d -- Yes --> f[Reduce stock]
    f --> g[Save the sale]
    g --> h[Clear cache key]
    g --> i[Update low-stock report]
    h --> j[Show receipt]
    i --> j
    c --> stop([End])
    e --> stop
    j --> stop
```

- The **diamonds** are decisions (`Yes` / `No` paths).
- After `Save the sale`, two steps run **in parallel** (clear the cache, update the report), and both must finish before the receipt is shown. That is a **fork and join**.

Use an activity diagram when the question is **"what are the steps and decisions?"** and a sequence diagram when the question is **"who talks to whom?"**.

### B7. Entity-Relationship Diagram (ERD)

An **ERD** designs the **database**: **entities** (tables), **attributes** (columns), **keys**, and **relationships**.

- **PK** (primary key): uniquely identifies a row.
- **FK** (foreign key): a column that points to another table's primary key.
- **UK** (unique key): a value that may not repeat.

**Cardinality** (how many on each side):

| Type | Meaning | Example |
|---|---|---|
| **1:1** | One row matches at most one row | A user and their profile |
| **1:N** | One row matches many rows | One category has many items |
| **M:N** | Many match many | Many items from many suppliers |

Mermaid's cardinality symbols (read from the **inside** to the **outside**):

| Symbol | Meaning |
|---|---|
| `\|\|` | Exactly one |
| `\|o` or `o\|` | Zero or one |
| `}o` or `o{` | Zero or many |
| `}\|` or `\|{` | One or many |

```mermaid
erDiagram
    categories ||--o{ items : groups
    items ||--o{ sales : "sold in"
    categories {
        int id PK
        string name UK
    }
    items {
        int id PK
        string name
        decimal price
        int stock
        int category_id FK
    }
    sales {
        int id PK
        int item_id FK
        int quantity
        datetime sold_at
    }
```

Read the first line: *"A category groups zero or many items; each item belongs to exactly one category."*

**Many-to-many needs a junction table.** A relational database cannot store M:N directly. If items can come from many suppliers and a supplier delivers many items, add a **junction table** (also called a bridge or associative table) with **two foreign keys**:

```mermaid
erDiagram
    items ||--o{ item_suppliers : "supplied through"
    suppliers ||--o{ item_suppliers : "supplies"
    items {
        int id PK
        string name
    }
    suppliers {
        int id PK
        string name
    }
    item_suppliers {
        int item_id FK
        int supplier_id FK
    }
```

The two foreign keys together can serve as the junction table's **composite primary key** (`item_id` plus `supplier_id`), so the same pair cannot appear twice.

**Common mistakes:**

- Storing a list in one column (`suppliers = "A, B, C"`). That breaks First Normal Form (next section).
- Putting the foreign key on the wrong side. In 1:N, the FK sits on the **"many"** side (`items.category_id`).

### B8. Normalization

**Normalization** organizes tables so that each fact is stored **once**, which prevents inconsistent data and update mistakes. We use three levels.

| Normal form | Rule | Plain meaning |
|---|---|---|
| **1NF** | Every cell holds **one** value, and rows are unique | No lists in a cell, no repeating columns |
| **2NF** | In 1NF, and **no partial dependency**: every non-key column depends on the **whole** key | Matters when the key has two or more columns |
| **3NF** | In 2NF, and **no transitive dependency**: non-key columns depend on the key, **not on other non-key columns** | "Facts about the key, the whole key, and nothing but the key" |

**Worked example.** The owner records deliveries in a notebook:

| delivery_id | delivery_date | supplier_name | supplier_phone | items_delivered |
|---|---|---|---|---|
| D1 | 2026-02-20 | Mang Tonyo Trading | 0917-000-0001 | Instant noodles x24, Bottled water x12 |
| D2 | 2026-02-22 | Mang Tonyo Trading | 0917-000-0001 | Canned sardines x10 |

**Step 1: 1NF.** The `items_delivered` cell holds a list. Split it so that **each row is one item of one delivery**. The key becomes `(delivery_id, item_name)`.

| delivery_id | delivery_date | supplier_name | supplier_phone | item_name | quantity |
|---|---|---|---|---|---|
| D1 | 2026-02-20 | Mang Tonyo Trading | 0917-000-0001 | Instant noodles | 24 |
| D1 | 2026-02-20 | Mang Tonyo Trading | 0917-000-0001 | Bottled water | 12 |
| D2 | 2026-02-22 | Mang Tonyo Trading | 0917-000-0001 | Canned sardines | 10 |

**Step 2: 2NF.** The key has two columns. `delivery_date`, `supplier_name` and `supplier_phone` depend only on `delivery_id` (**part** of the key). Split them out:

| deliveries | | | |
|---|---|---|---|
| **delivery_id (PK)** | delivery_date | supplier_name | supplier_phone |
| D1 | 2026-02-20 | Mang Tonyo Trading | 0917-000-0001 |
| D2 | 2026-02-22 | Mang Tonyo Trading | 0917-000-0001 |

| delivery_items | | |
|---|---|---|
| **delivery_id (PK, FK)** | **item_name (PK)** | quantity |
| D1 | Instant noodles | 24 |
| D1 | Bottled water | 12 |
| D2 | Canned sardines | 10 |

**Step 3: 3NF.** In `deliveries`, `supplier_phone` depends on `supplier_name`, not directly on `delivery_id`. That is a **transitive dependency**: if the phone changes, you would edit many delivery rows. Move supplier facts to their own table, and link items by `item_id` to the existing `items` table:

| suppliers | | |
|---|---|---|
| **supplier_id (PK)** | name | phone |
| 1 | Mang Tonyo Trading | 0917-000-0001 |

| deliveries | | |
|---|---|---|
| **delivery_id (PK)** | delivery_date | supplier_id (FK) |
| D1 | 2026-02-20 | 1 |
| D2 | 2026-02-22 | 1 |

| delivery_items | | | |
|---|---|---|---|
| **delivery_id (PK, FK)** | **item_id (PK, FK)** | quantity | |
| D1 | 3 | 24 | |
| D1 | 2 | 12 | |
| D2 | 1 | 10 | |

(`item_id` values come from the `items` table of Module 4.) The phone number is now stored **once**.

```mermaid
erDiagram
    suppliers ||--o{ deliveries : sends
    deliveries ||--|{ delivery_items : contains
    items ||--o{ delivery_items : "appears in"
    suppliers {
        int id PK
        string name
        string phone
    }
    deliveries {
        string id PK
        date delivery_date
        int supplier_id FK
    }
    delivery_items {
        string delivery_id FK
        int item_id FK
        int quantity
    }
    items {
        int id PK
        string name
    }
```

**When is denormalizing acceptable?** Denormalization means **deliberately storing a fact more than once**. It is acceptable when you have a clear reason:

| Reason | Example |
|---|---|
| **Preserving history** | A sale stores the `unit_price` at the time of sale, because the item's price changes later and old receipts must not change |
| **Read-heavy performance** | A reporting table or a Redis cache holds a precomputed copy to avoid expensive joins |

> **Design lens:** normalize **first**, then denormalize **on purpose** and **write down why** (an ADR is perfect for this). A duplicate that you did not decide on is a bug waiting to happen.

**Common mistake:** normalizing blindly forever. 3NF is the target for this course; going further is rarely needed.

### B9. From Classes to Tables

Your class diagram and your ERD describe the **same domain** in two languages:

| Class diagram | ERD |
|---|---|
| Class `Item` | Table `items` |
| Attribute `price` | Column `price` |
| Association "Sale refers to Item" (`0..*` to `1`) | Foreign key `sales.item_id` |
| Many-to-many between two classes | **Junction table** |
| Inheritance (`PerishableItem`) | A design choice: one table with an extra nullable column, or a separate table (document the choice in an ADR) |
| Methods (`is_low()`) | **No equivalent**: tables hold data, not behavior |

When you build with an ORM in Module 15, these mappings become code.

### B10. The Design Document

A **design document** records **what you are building and why**, so that teammates, reviewers and your future self can understand the system. Your final project needs one, and your defense will use it.

| Section | What it contains |
|---|---|
| **1. Purpose and scope** | The problem, who it is for, and what is **out of scope** |
| **2. Users and use cases** | Actors and a use case diagram, with specifications for key use cases |
| **3. Functional requirements** | What the system does, as a numbered list (FR-1, FR-2, ...) |
| **4. Non-functional requirements** | **Measurable** quality targets (NFR-1, ...) |
| **5. Architecture overview** | A diagram of the parts (web, database, Redis) and the stack |
| **6. Data model** | The ERD and a short description of each table |
| **7. Key sequences** | Sequence diagrams for the important flows |
| **8. Class diagram** | The main classes and relationships |
| **9. Scaling Plan** | The eight system design concepts: applies or not, and why (**drafted in Modules 12 and 13**) |
| **10. ADRs** | A list of key decisions (Architecture Decision Records, **written in Module 14**) |
| **11. Risks and open questions** | What could go wrong, and what you still need to decide |

A requirement is **good** when it is specific and testable:

| Weak | Strong |
|---|---|
| FR: "The system manages items." | **FR-3:** A cashier can record a sale of 1 or more units of an item, and the item's stock decreases by that quantity. |
| NFR: "The site must be fast." | **NFR-1:** Item lookup responds in under 300 ms for 95% of requests with 10,000 items stored. |
| NFR: "Must be secure." | **NFR-2:** All database queries are parameterized and passwords are never stored in the repository. |

Notice how the **non-functional requirements drive design decisions**: NFR-1 is the reason Redis caching exists in the architecture.

> **Design lens:** the design document is a **living** document. Your first draft will be wrong in places, and that is fine. Updating it as you learn is part of the process, and the Git history shows it.

### B11. Eight System Design Concepts Thread

This module does not implement any of the eight concepts, but your design document is where they are **planned**:

- Each **non-functional requirement** (speed, availability, growth) points to one or more concepts (caching, replication, load balancing, monitoring).
- Your **architecture overview** and **sequence diagrams** should show where Redis sits and where a load balancer could go.
- The **Scaling Plan section** (section 9) is a placeholder now; you fill it in during Modules 12 and 13, and it must cover **all eight** concepts as "applies / does not apply, and why."

---

## C. Analogies and Use Cases

### Analogies

**1. Diagrams are the plan for building a house.**
Before the barangay builder pours concrete, the owner agrees on a floor plan (use cases and class diagram), a wiring and plumbing plan (sequence diagram), and a lot map (ERD). Moving a wall on paper is free; moving it after the concrete dries is expensive.
*Design lesson: cheap changes happen on paper.*

**2. A junction table is the "suki list" between buyers and sellers.**
A palengke vendor sells to many regular customers (suki), and each customer buys from many vendors. You cannot write all of that inside a single customer or vendor record. You keep a separate list of pairs: "this customer buys from this vendor." Each line in that list is a junction table row.
*Design lesson: many-to-many relationships need their own table.*

**3. Normalization is writing a customer's address once in the listahan, not on every receipt.**
If you rewrite the address on every receipt and the customer moves, you must correct hundreds of receipts and will surely miss some. Keep the address in one place and refer to it. The exception is the **price on the receipt**: that must stay as it was on that day, which is **deliberate denormalization**.
*Design lesson: store each fact once, unless history demands otherwise.*

### Use Cases

**1. Online store design review.** Before building, the team draws a sequence diagram for "checkout" and notices the payment step has no failure path. They add one on paper and avoid a bug that would have charged customers twice.
*Design lesson: sequence diagrams find missing steps before code exists.*

**2. School portal data model.** The registrar's spreadsheet lists each student with their section, adviser and adviser's email on every row. After normalization, the adviser's email is stored once, so a change takes one edit instead of 400.
*Design lesson: normalization prevents update anomalies.*

**3. Ride-hailing startup onboarding a new developer.** The design document, with a use case diagram, an ERD and the main sequence diagrams, lets the new person understand the system in an afternoon instead of reading thousands of lines of code.
*Design lesson: good documentation is a way to share understanding at scale.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- Each UML diagram answers a **different question**; pick the one that fits.
- **Use case** diagrams show actors and goals; **class** diagrams show structure and relationships; **sequence** diagrams show messages over time; **activity** diagrams show workflows.
- Know the five relationships (association, aggregation, composition, inheritance, dependency) and **multiplicity** (`1`, `0..1`, `0..*`, `1..*`).
- An **ERD** uses PK and FK; the foreign key sits on the **"many"** side; **M:N** needs a **junction table**.
- **1NF:** atomic values. **2NF:** no partial dependency. **3NF:** no transitive dependency.
- **Denormalize on purpose** (history, read performance) and document why.
- A **design document** has requirements (functional and measurable non-functional), architecture, data model, key sequences, a Scaling Plan and ADRs.
- Diagrams written as text (Mermaid) can live in Git and change with the code.

### FAQs

**1. Do I need all the UML diagrams for every project?**
No. Use the ones that answer your real questions. For this course you need a use case diagram, a class diagram, at least one sequence diagram and an ERD. The activity diagram is optional.

**2. What is the difference between aggregation and composition?**
Both mean "has-a." In **composition**, the parts cannot exist without the whole (delete the order, and its lines go too). In **aggregation**, the parts can exist alone (delete a category, and the items may still exist elsewhere). When in doubt, ask whether deleting the whole should delete the parts.

**3. My Mermaid diagram shows `Parse error on line 5`. What is wrong?**
Usually a typo in a keyword, a missing `end`, a special character in a label (put the label in quotes), or smart quotes pasted from a word processor. Look at the line the error names, and compare it with a working example.

**4. Why does my diagram show as plain text on GitHub?**
The code fence must be written exactly as three backticks followed by `mermaid`, with a blank line before the fence. Also make sure the file extension is `.md`.

**5. How do I know if my tables are in 3NF?**
For each table, ask: "Does every non-key column describe the key, the whole key and nothing but the key?" If a column describes another non-key column (like a phone number describing a supplier name), move it to its own table.

**Next up:** In **Module 11** you will learn design patterns (such as Repository, Service layer and Strategy) and the ORM concepts that will turn today's class diagram and ERD into code.

---

## E. Guided Drills / Code Projects

> **This module is design-based, and every drill produces a checkable file.** Everything is written in Markdown inside `docs/` in your Git repository, so your diagrams are versioned along with your code.

### Lab Session Plan

| Meeting | Time | Activity | Where |
|---|---|---|---|
| **1** | 0:00 to 0:50 | Concepts: use case, class, sequence, activity | In class |
| **1** | 0:50 to 2:30 | **Drill 1:** draw four diagrams for the tracker | In class (lab) |
| **1** | 2:30 to 3:00 | Pick your own final project idea; list 8 features | In class |
| **2** | 0:00 to 0:50 | Concepts: ERD, normalization, design document | In class |
| **2** | 0:50 to 2:20 | **Drill 2:** ERD and normalization | In class (lab) |
| **2** | 2:20 to 3:00 | Start **Drill 3** (your design document) | In class (lab) |
| After class | | Finish **Drill 3** and commit | After class / async |

**Lab PC tips:** you only need VS Code and a browser, no Docker. Keep `docs/design.md` in a Git repository and **push** often, because GitHub is the quickest place to see your Mermaid diagrams drawn.

### Drill 1 (Guided): Four Diagrams for the Tracker — *Meeting 1*

**Step 1.** Open (or create) a repository for your design work, and create the file.

```powershell
mkdir design-docs
cd design-docs
git init
mkdir docs
New-Item docs\design.md -ItemType File
code .
```

```bash
mkdir design-docs && cd design-docs
git init
mkdir docs && touch docs/design.md
code .
```

**Step 2.** In `docs/design.md`, add a title and the **use case diagram** from section B3. Copy the whole code block, including the fence.

````markdown
# Sari-Sari Inventory Tracker: Design Document

## 2. Users and use cases

```mermaid
flowchart LR
    owner([Store Owner])
    cashier([Cashier])
    subgraph SYS[Sari-Sari Inventory Tracker]
        uc1([Manage items])
        uc2([Search items])
        uc3([Record sale])
        uc4([Check stock])
        uc5([View low-stock report])
        uc6([Restock item])
    end
    owner --- uc1
    owner --- uc5
    owner --- uc6
    cashier --- uc2
    cashier --- uc3
    uc3 -.->|"include"| uc4
    uc6 -.->|"extend"| uc5
```
````

**Step 3.** Open the preview (or push to GitHub) and confirm that you see two actors, a boxed system, and six use cases with two dotted arrows labeled `include` and `extend`.

**Step 4.** **Change one thing:** add a new use case `Print receipt` to the boxed system and connect it from the cashier. Re-render and confirm that it appears.

**Step 5.** Add the **class diagram** (section B4) under a heading `## 8. Class diagram`. Confirm it shows a `<<interface>>` label on `ItemRepository` and `ItemCache`, and a hollow-diamond line from `Category` to `Item`.

**Step 6.** Add the **sequence diagram** (section B5) under `## 7. Key sequences`. Confirm that the `alt` box shows both `cache hit` and `cache miss` paths.

**Step 7.** Add the **activity diagram** (section B6) under `### Record sale workflow`. Confirm that two arrows leave `Save the sale` and both reach `Show receipt`.

**Step 8.** Commit your work.

```powershell
git add docs/design.md
git commit -m "Add use case, class, sequence and activity diagrams for the tracker"
```

**Checks:** all four diagrams render; you can explain in one sentence which question each answers; and you can point to the **fork and join** in the activity diagram.

### Drill 2 (Semi-Guided): ERD and Normalization — *Meeting 2*

**Part A: ERD from your midterm schema.** Open your midterm `schema.sql`. Complete this starter by filling in each `# TODO` so that it matches **your** tables (or the tracker's):

````markdown
## 6. Data model

```mermaid
erDiagram
    categories ||--o{ items : groups
    %% TODO: add the relationship from items to sales (one item, many sales)
    categories {
        int id PK
        string name UK
    }
    items {
        %% TODO: list the 5 columns of items, marking the PK and the FK
    }
    sales {
        %% TODO: id, item_id, quantity, sold_at, with PK and FK marked
    }
```
````

**Check:** the foreign keys are on the **"many"** side, and the cardinality symbols read correctly aloud ("An item is sold in zero or many sales").

**Part B: normalize a notebook.** Start from the delivery notebook in section B8 (the `deliveries` sheet with the `items_delivered` list). Do **not** read the worked solution first.

1. Write the table in **1NF**. What is its key?
2. Identify the **partial dependencies**. Which columns depend on only part of the key? Write the **2NF** tables.
3. Identify the **transitive dependency**. Write the **3NF** tables.
4. Draw the final ERD in Mermaid.
5. Answer in one sentence each: *Why is `supplier_phone` stored only once now?* and *Which table is the junction table?*

**Check your answer** against the final tables and ERD in section B8. Yours may use different names or key choices, and that is fine, as long as **each fact is stored once** and the relationships are correct.

**Part C: a denormalization decision.** In the tracker, `items.price` changes over time. Write a **3-sentence note** answering: *If a sale only stores `item_id` and `quantity`, what goes wrong when the price changes next month? What column would you add to `sales` to fix it, and is that a violation of 3NF?* (Hint: it is deliberate denormalization to preserve history.)

**Commit** your ERD and notes.

### Drill 3 (Challenge): Draft Design Document for Your Final Project — *async*

**Requirements.** Choose your **own final project idea** (a topic that is not the tracker) and write the first draft of its design document at `docs/design.md`.

**Acceptance criteria:**

- All 11 sections from section B10 are present. Sections **9 (Scaling Plan)** and **10 (ADRs)** may contain placeholders: section 9 lists the **eight concepts** with "TBD," and section 10 lists **at least 3 decisions** you expect to document (for example, "Choice of database," "Where to cache," "Session storage").
- **Use case diagram** with at least 2 actors and at least 6 use cases, and a **specification** for 2 of them.
- **Functional requirements:** at least 8, numbered (FR-1, FR-2, ...), each specific and testable.
- **Non-functional requirements:** at least 4, numbered, each **measurable** (a number or a clear condition).
- **Class diagram:** at least 4 classes, with at least **3 different relationship types**, with multiplicity on at least 2 relationships.
- **Sequence diagram:** at least one, for a key flow, with an **`alt`** block and a **Redis cache path**.
- **ERD:** at least 4 entities, with PK and FK marked, correct cardinality, and at least **one M:N relationship** resolved with a junction table.
- A short note showing your tables are in **3NF**, plus any **deliberate denormalization** with a reason.
- All diagrams are Mermaid (or exported draw.io images committed in `docs/`).
- At least 3 commits with clear messages.

**Start from this skeleton:**

~~~markdown
# <Project name>: Design Document

## 1. Purpose and scope
<2 to 4 sentences. What problem? For whom? What is out of scope?>

## 2. Users and use cases
<use case diagram + 2 specifications>

## 3. Functional requirements
| ID | Requirement |
|---|---|
| FR-1 | ... |

## 4. Non-functional requirements
| ID | Requirement (measurable) | Why it matters |
|---|---|---|
| NFR-1 | ... | ... |

## 5. Architecture overview
<diagram: web, database, Redis, and anything else>

## 6. Data model
<ERD + one line per table>

## 7. Key sequences
<sequence diagram(s)>

## 8. Class diagram
<class diagram>

## 9. Scaling Plan (draft later in Modules 12 and 13)
| Concept | Applies? | Notes |
|---|---|---|
| Caching | TBD | |
| Monitoring | TBD | |
| Async processing | TBD | |
| Load balancing | TBD | |
| Replication | TBD | |
| Sharding | TBD | |
| CDN | TBD | |
| CAP theorem | TBD | |

## 10. ADRs (to be written in Module 14)
1. ...
2. ...
3. ...

## 11. Risks and open questions
- ...
~~~

### Graded Deliverable: Draft Design Document

| Item | Details |
|---|---|
| Output | **Draft design document** |
| Contents | `docs/design.md` in a GitHub repository, meeting every acceptance criterion in Drill 3 |
| Due | At the start of your first **Module 11** meeting (week of Mar 1 to 6), unless your instructor sets a different time |
| Submission | Repository URL (with the file path) on the learning platform. Make sure the diagrams are **visible** on GitHub |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Requirements (functional and non-functional) | 20 | At least 8 specific FRs and 4 measurable NFRs; NFRs justify design choices |
| UML diagrams | 30 | Correct use case, class and sequence diagrams (about 10 points each); relationships, multiplicity and `alt` used correctly |
| ERD and normalization | 25 | Correct PK/FK and cardinality; M:N resolved; 3NF reasoning; any denormalization explained |
| Document completeness and structure | 15 | All 11 sections present; Scaling Plan and ADR placeholders ready for later modules |
| Clarity and Git history | 10 | Readable diagrams (one idea each); at least 3 clear commits; diagrams render on GitHub |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Diagram shows as plain text | The fence is not exactly three backticks followed by `mermaid`, or the file is not `.md` | Fix the fence; leave a blank line before it |
| `Parse error on line N` | Typo, missing `end`, or an unquoted special character in a label | Read the named line; wrap labels containing special characters in double quotes |
| Smart quotes (`“ ”`) break a diagram | Text pasted from a word processor | Retype the quotes as straight `"` characters |
| In `classDiagram`, an arrow points the wrong way | Direction confusion | The arrow points from the class that **uses or knows** to the class **being used or known**; for inheritance, the triangle sits at the parent |
| In `erDiagram`, the relationship reads backward | Cardinality symbols swapped | Read aloud from left to right: *"A [left] ... [right]"*; swap the symbols if the sentence is wrong |
| Attribute line fails in an `erDiagram` | Wrong format | Use `type name` and an optional key (`int id PK`); no commas |
| Participant names with spaces break a `sequenceDiagram` | Spaces in an identifier | Declare `participant C as Controller` and use `C` in messages |
| VS Code preview shows no diagram | Built-in preview does not draw Mermaid | Install a Mermaid-capable Markdown preview extension, or push to GitHub |
| Diagram is too big to read | Too much detail | Split it into two diagrams; one question per diagram |
| You cannot decide between aggregation and composition | The lifetime relationship is unclear | Ask: "If the whole is deleted, must the parts disappear?" Yes means composition |
| A table seems to violate 3NF but you are unsure | Hidden dependency between non-key columns | For each non-key column, ask: "Does it describe the key, or another column?" |

### Stretch Goal (optional)

Draw your **architecture overview** (section 5) in draw.io, export it as SVG or PNG, and add it to `docs/` with a Markdown image link and meaningful alt text (for example, `![Architecture: browser, web, MySQL, Redis](architecture.png)`). Then write two sentences comparing text-based diagrams (Mermaid) and drawn diagrams (draw.io): when is each easier to maintain?

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** You want to show the **order of messages** between the browser, the controller, the service, Redis and the database for one cached lookup. Which diagram fits best?

- A. Use case diagram
- B. Sequence diagram
- C. ERD
- D. Class diagram

**Correct Answer: B**
A sequence diagram shows messages over time for one scenario. D is tempting because it also shows the same participants, but it shows **structure**, not order.

---

**Question 2.** Read this line from a Mermaid class diagram:

```text
Order "1" *-- "1..*" OrderLine
```

What does it mean?

- A. An order is a kind of order line
- B. An order uses an order line temporarily
- C. An order owns one or more order lines, and the lines cannot exist without the order
- D. An order line may belong to zero or many orders

**Correct Answer: C**
`*--` is **composition** ("owns"), and `1..*` means one or many lines per order. B describes a dependency, which is drawn with a dashed arrow.

---

**Question 3.** In an ERD, a category has many items and each item belongs to exactly one category. Where does the foreign key go?

- A. In `categories`, as `item_id`
- B. In both tables
- C. In a separate junction table
- D. In `items`, as `category_id`

**Correct Answer: D**
The foreign key goes on the **"many"** side. A would force a category to hold a list of items, which breaks First Normal Form. C is only needed for many-to-many.

---

**Question 4.** A table `orders(order_id, product_id, product_name, quantity)` has the composite key `(order_id, product_id)`. `product_name` depends only on `product_id`. Which normal form does this violate, and what is the fix?

- A. 1NF; split `quantity` into separate columns
- B. 3NF; add an index
- C. 2NF (partial dependency); move `product_name` into a `products` table keyed by `product_id`
- D. No violation; this table is fine

**Correct Answer: C**
A column that depends on only **part** of a composite key is a partial dependency, and that breaks 2NF. B is wrong: 3NF is about dependencies between non-key columns.

---

**Question 5.** Which statement about many-to-many relationships is correct?

- A. Store the list of related IDs in one column, separated by commas
- B. Add a junction table that holds the two foreign keys, one row per pair
- C. Duplicate the table
- D. Use a primary key with no foreign keys

**Correct Answer: B**
A relational database models M:N with a **junction table**. A breaks First Normal Form, because the cell would contain several values.

---

**Question 6.** (Design reasoning) The `sales` table stores `unit_price` (a copy of the item's price at the time of sale), even though `items.price` already exists. A classmate says this violates normalization and must be removed. What is the best response?

- A. Agree; always remove all duplicated data
- B. Disagree: it is **deliberate denormalization** to preserve history, because the item's price will change and old receipts must keep the original price
- C. Agree; unit price should be calculated from the current item price
- D. Disagree; normalization does not apply to money

**Correct Answer: B**
The two values answer different questions: the current price and the price paid on that day. C would rewrite history every time a price changes. D is wrong because normalization applies to all data.

---

**Question 7.** (Short scenario) Your teammate writes the non-functional requirement "The system must be fast." Rewrite it so it is useful for design, and name one design decision it could justify.

**Model Answer:** A measurable version: "Item lookup responds in under 300 ms for 95% of requests with 10,000 items stored." It could justify adding a **Redis cache** (cache-aside with a TTL) for item lookup, plus a database index on the lookup column. A measurable requirement can be tested, and it connects directly to design choices.

---

**Question 8.** (Short scenario) You draw a class diagram in which `ItemService` has solid arrows to the concrete classes `MySQLItemRepository` and `RedisItemCache`. What would you change to follow Dependency Inversion, and what benefit do you gain?

**Model Answer:** Draw (and implement) `ItemService` with dependencies on **interfaces** such as `ItemRepository` and `ItemCache`, using dashed dependency arrows, and make the MySQL and Redis classes implement those interfaces. The benefit is that you can swap implementations or use fakes in tests without changing the service.
