# Module 4 — Flask, the MVC Concept, and an XAMPP CRUD Mini Project

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 4 of 16 (Prelim term) |
| Calendar window | Weeks 4 and 5, Jan 4 to 12 |
| Meetings | 3 meetings of about 3 hours each (2 in Week 4, 1 in Week 5) |
| Meeting split | **Meeting 1:** web foundations (HTTP, DNS, HTTPS/TLS and REST), Flask, Jinja and the MVC idea. **Meeting 2:** SQL, transactions, XAMPP, PyMySQL and parameterized queries. **Meeting 3:** mini project lab + Prelim review |
| Estimated study time | About 9 hours in class + 6 to 8 hours after class |
| Tools needed | Python 3.12+, VS Code, Git, a web browser, **XAMPP** (MySQL/MariaDB and Apache for phpMyAdmin) |
| Versions assumed | Flask 3.x, PyMySQL 1.x, MariaDB as bundled with XAMPP (MySQL-compatible) |
| Focus of this module | **Applying code in the computer lab.** Reading time is kept short so you can build and run each piece |
| Pacing note | This is the densest module in the Prelim term. Do the **pre-reading** (sections B1 and B5) before Meeting 1 if you can |

### Learning Objectives

By the end of this module, you will be able to:

1. **Explain** how a browser and a server communicate with HTTP, and describe DNS lookup and HTTPS/TLS at a high level.
2. **Build** Flask routes and Jinja2 templates that show data and accept form input.
3. **Describe** the roles of **Model, View and Controller** and point to each in a small Flask app (concept only).
4. **Write** SQL (`CREATE TABLE`, `INSERT`, `SELECT ... WHERE`, `UPDATE`, `DELETE`, `JOIN`) and run it in XAMPP.
5. **Build** a Flask CRUD app that talks to MySQL through PyMySQL using **parameterized queries**, and **explain** why SQL must never be built with f-strings.
6. **Recognize** resource-oriented REST conventions and explain how a database transaction keeps related changes together.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Functions, dictionaries, lists, `try` / `except` | Modules 1 and 2 |
| Virtual environments, `pip install`, `requirements.txt` | Module 2 |
| Git commits, `.gitignore`, GitHub, README | Module 3 |
| PEP 8 naming and project layout (Flask's `templates/` and `static/` are required names) | Module 3 |

### What You Will Produce

A **Flask CRUD mini project** (list, add, edit, delete) on XAMPP MySQL, pushed to **GitHub with a README**. Each student picks a topic (student records, library, inventory, and so on). The instructor's worked example is the **Sari-Sari Store Inventory Tracker** using `categories` and `items` tables with raw SQL.

> **Start a new folder and a new repository for this project.** Do not put it inside your Module 3 command-line project. That project already has a package named `app/`, and a Flask file named `app.py` would clash with it.

---

## B. Main Lesson

### B1. HTTP Basics

The web works on a **client/server** model. The **client** (your browser) sends a **request**; the **server** (your Flask app) sends back a **response**. They speak **HTTP**.

```mermaid
sequenceDiagram
    participant B as Browser (client)
    participant F as Flask app (server)
    B->>F: GET /  (show me the item list)
    F-->>B: 200 OK + HTML page
    B->>F: POST /items/add  (name, price, stock)
    F-->>B: 302 Redirect to /
    B->>F: GET /
    F-->>B: 200 OK + updated HTML page
```

| Part | What it is | Example |
|---|---|---|
| **URL** | Address of a resource | `http://127.0.0.1:5000/items/add` |
| **Method** | What you want to do | `GET`, `POST` |
| **Status code** | Outcome of the request | `200`, `302`, `404` |
| **Body** | The content sent or returned | HTML, form data |

| Method | Use it for | Rule of thumb |
|---|---|---|
| **GET** | Reading or searching | Should never change data. Safe to refresh and bookmark |
| **POST** | Sending data that changes something | Add, edit, delete: forms use POST |

| Status code | Meaning |
|---|---|
| `200 OK` | Success |
| `301` / `302` | Redirect to another URL |
| `400 Bad Request` | The request was malformed (for example, a missing form field) |
| `404 Not Found` | No such page or record |
| `500 Internal Server Error` | Your code crashed |

**Common mistake:** using a link (GET) to delete a record. A search engine or a browser pre-loader can "click" links, so deleting must be a **POST** form.

**DNS and HTTPS/TLS (briefly).** DNS looks up a human-readable host name such as `school.example` and returns an IP address that the browser can connect to. HTTPS is HTTP carried through TLS: TLS helps the browser verify the site's certificate and encrypts traffic in transit. This lesson uses local `http://localhost` addresses; the public tunnel in Module 16 supplies HTTPS for its public URL.

**REST resource conventions (concept preview).** A REST API names the resource in the URL and uses the HTTP method to describe the action: `GET /api/items/42` reads one item, `POST /api/items` creates one, `PATCH /api/items/42` changes selected fields, and `DELETE /api/items/42` removes it. Prefer resource names such as `/items`, not action names such as `/getItem`. The Module 4 project uses Flask routes and server-rendered forms; students do not have to build a separate REST API.

These are overview concepts from the [Part 1 system design transcript](../Back%20100%2B%20System%20Design%20Concepts%20Explained%20%E2%80%94%20Part%201.md); use the official docs for implementation details.

### B2. Flask Basics

**Flask** is a small Python **web framework**: a library that handles requests and responses so you write only your own logic.

Create a project folder, a virtual environment and install the two packages we need (steps are in Drill 1):

```powershell
pip install flask pymysql
```

A route connects a URL to a Python function:

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Hello, sari-sari store!"
```

| Piece | Meaning |
|---|---|
| `Flask(__name__)` | Creates the application object |
| `@app.route("/")` | A **decorator** that says "run this function when someone visits `/`" |
| `request.form` | Data sent by an HTML form (POST) |
| `request.args` | Data in the URL after `?` (GET), such as `?q=water` |
| `redirect(url_for("index"))` | Send the browser to another route by **function name** |
| `render_template("index.html", items=items)` | Fill a template with data and return HTML |

**Running the development server:**

```powershell
flask --app app run --debug
```

```text
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

Open `http://127.0.0.1:5000` in your browser. Debug mode reloads the app when you save a file and shows detailed errors.

> **Warning:** debug mode is for **development only**. Its error page can run code on your machine, so it must **never** be exposed to the internet. In Module 5 you will switch to a production server, and in Module 16 you will check that debug is off before showing your app through a tunnel.

**Common mistakes:**

- Naming your file `flask.py`. It shadows the real library and causes a confusing `ImportError`.
- Editing a template or a route but looking at an old browser page. Save the file, then refresh.

### B3. Jinja2 Templates

**Jinja2** is the template language Flask uses. A template is an HTML file with placeholders. Flask looks for templates in a folder named exactly `templates/` and for static files (CSS, images) in `static/`.

| Syntax | Meaning | Example |
|---|---|---|
| `{{ value }}` | Print a value | `{{ item.name }}` |
| `{% for x in list %}` | Loop | `{% for item in items %}` |
| `{% if condition %}` | Decision | `{% if item.stock <= 10 %}` |
| `{% extends "base.html" %}` | Reuse a parent layout | Child pages share the header |
| `{% block content %}` | A slot the child fills | Page-specific content |
| `{{ url_for('static', filename='style.css') }}` | Link to a file in `static/` | Stylesheet |

Jinja **escapes** values by default, so `<script>` typed by a user is shown as text instead of running. That protects you from a common attack (cross-site scripting).

**Template inheritance** avoids repeating the page header on every page:

```html
<!-- templates/base.html -->
<!doctype html>
<html lang="en">
<head><title>{% block title %}Sari-Sari Inventory{% endblock %}</title></head>
<body>
  <h1>Sari-Sari Inventory</h1>
  {% block content %}{% endblock %}
</body>
</html>
```

```html
<!-- templates/index.html -->
{% extends "base.html" %}
{% block content %}
  <p>Items in stock: {{ items|length }}</p>
{% endblock %}
```

**Common mistake:** putting templates in the wrong folder (`template/` or `html/`). Flask cannot find them and raises `TemplateNotFound`.

### B4. The MVC Concept (Concept Only)

**MVC** (Model, View, Controller) is a way to split an application so that each part has one job.

| Part | Job | In our Flask app |
|---|---|---|
| **Model** | Data and business rules | The database tables and the code that reads and writes them |
| **View** | What the user sees | Jinja2 templates in `templates/` |
| **Controller** | Receives the request, uses the model, chooses the view | Flask route functions |

```mermaid
flowchart LR
    U[User / Browser] -->|request| C[Controller<br/>Flask route]
    C -->|asks for or changes data| M[Model<br/>data and rules]
    M -->|data| C
    C -->|picks template, passes data| V[View<br/>Jinja2 template]
    V -->|HTML response| U
```

**Why separate them?** Changes become easier (redesign the page without touching SQL), testing becomes easier, and teammates can work on different parts without stepping on each other.

> **Design lens:** in this module, **you will not implement MVC**. Your `app.py` will hold routes, SQL and validation together in one file on purpose. That is fine for a small app. You will *feel* the pain of that mixing later, and Module 15 shows how MVC fixes it. For now, only learn to point at the three roles.

A preview of the **final project** layout (do not build this yet):

```text
project/
├── app/
│   ├── models/        # M
│   ├── controllers/   # C
│   ├── templates/     # V
│   └── services/
└── ...
```

**Common mistake:** thinking MVC is a Flask feature. It is a design idea; Flask lets you organize your code any way you like, and names like `models/` and `controllers/` are team conventions.

### B5. Relational Database and SQL Basics

A **relational database** stores data in **tables**. A table has **columns** (fields) and **rows** (records).

- A **primary key** (PK) uniquely identifies each row (for example, `id`).
- A **foreign key** (FK) points to a primary key in another table, linking the two.

```mermaid
erDiagram
    categories ||--o{ items : contains
    categories {
        int id PK
        string name
    }
    items {
        int id PK
        string name
        decimal price
        int stock
        int category_id FK
    }
```

This reads: one category contains **zero or many** items; each item belongs to exactly one category.

| Statement | Purpose | Example |
|---|---|---|
| `CREATE TABLE` | Define a table | See `schema.sql` below |
| `INSERT` | Add a row | `INSERT INTO items (name, price, stock, category_id) VALUES ('Coffee sachet', 8.00, 50, 2);` |
| `SELECT ... WHERE` | Read rows | `SELECT name, price FROM items WHERE stock <= 10;` |
| `UPDATE` | Change rows | `UPDATE items SET stock = stock + 10 WHERE id = 2;` |
| `DELETE` | Remove rows | `DELETE FROM items WHERE name = 'Potato chips';` |
| `JOIN` | Combine tables | `... FROM items i JOIN categories c ON c.id = i.category_id` |

> **Warning:** `UPDATE` and `DELETE` **without** a `WHERE` clause change **every row**. Always write the `WHERE` first.

The schema for our running example (`schema.sql`):

```sql
CREATE DATABASE IF NOT EXISTS sari_sari
    CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sari_sari;

CREATE TABLE IF NOT EXISTS categories (
    id   INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS items (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    price       DECIMAL(8,2) NOT NULL,
    stock       INT NOT NULL DEFAULT 0,
    category_id INT NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories (id)
);

INSERT IGNORE INTO categories (name) VALUES
    ('Canned goods'), ('Drinks'), ('Snacks'), ('Noodles');

INSERT INTO items (name, price, stock, category_id) VALUES
    ('Canned sardines', 25.00, 6, 1),
    ('Bottled water', 20.00, 0, 2),
    ('Instant noodles', 14.50, 24, 4),
    ('Potato chips', 18.00, 15, 3);
```

Money uses `DECIMAL`, not `FLOAT`, because decimals avoid rounding surprises. Running the `INSERT INTO items` section twice **adds the items twice**, so run the file once on a fresh database.

**Transaction and ACID preview.** A sale has two related effects: reduce the item's stock and record the sale. A transaction groups those writes so the app does not leave only half of the change behind. In this conceptual example, `sales` is an additional table that a project would define in its schema:

```sql
START TRANSACTION;
UPDATE items SET stock = stock - 1 WHERE id = 3 AND stock > 0;
-- The application checks that exactly one row changed.
INSERT INTO sales (item_id, quantity) VALUES (3, 1);
COMMIT;
-- If the stock update changed no row, or a later step failed, use ROLLBACK instead.
```

| ACID property | Meaning in this example |
|---|---|
| **Atomicity** | Stock reduction and sale record both happen, or neither does. |
| **Consistency** | Database rules and the app's stock rule still hold after the transaction. |
| **Isolation** | Concurrent sales do not see another sale's unfinished changes. |
| **Durability** | After `COMMIT`, the database keeps the sale through a restart. |

The example connects the transaction idea from the [Part 2 system design transcript](../100%2B%20System%20Design%20Concepts%20For%20Beginners%20-%20Part%2002.md) to the course's inventory project. It is a concept example until a `sales` table and transaction handling are added to a project.

**Common mistake:** deleting a category that still has items. The foreign key blocks it, with an error like `Cannot delete or update a parent row: a foreign key constraint fails`. That error is the database protecting your data.

### B6. XAMPP and phpMyAdmin

**XAMPP** is a bundle that installs a local web server and database on your computer. It contains **Apache** (web server), **MariaDB** (a database that is **MySQL-compatible**, so we say "MySQL"), **PHP** and **Perl**. You will use the database, and Apache only to serve **phpMyAdmin**, a web page for managing the database.

1. Open the **XAMPP Control Panel**.
2. Click **Start** next to **MySQL**. Also click **Start** next to **Apache** (phpMyAdmin is served by Apache).
3. Open `http://localhost/phpmyadmin` in your browser.
4. Use the **Import** tab to import `schema.sql`, or the **SQL** tab to paste and run it.

> **Security note:** XAMPP's default **`root` user with an empty password** is for **local learning only**. Never use it on a computer that other people can reach over a network, and never use it in a real deployment.

> **Design lens:** XAMPP is the **A-M-P** of a **LAMP stack** (Linux, Apache, MySQL, PHP). You will compare stacks in Module 14, and see how our own stack (Flask, MySQL, Redis, Docker) differs.

### B7. PyMySQL: Connecting Flask to MySQL

**PyMySQL** is a Python library that lets your code talk to MySQL.

```python
import pymysql

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="sari_sari",
    cursorclass=pymysql.cursors.DictCursor,   # rows come back as dictionaries
)

with connection.cursor() as cursor:
    cursor.execute("SELECT name, stock FROM items WHERE stock <= %s", (10,))
    for row in cursor.fetchall():
        print(row["name"], row["stock"])

connection.close()
```

```text
Canned sardines 6
Bottled water 0
```

| Piece | Meaning |
|---|---|
| **Connection** | An open line to the database |
| **Cursor** | The object that runs SQL and holds the results |
| `execute(sql, params)` | Run a query |
| `fetchall()` / `fetchone()` | Get all rows or one row |
| `commit()` | Save `INSERT` / `UPDATE` / `DELETE` changes permanently |
| `close()` | Release the connection |

**Common mistakes:**

- Forgetting `connection.commit()` after an `INSERT`, `UPDATE` or `DELETE`. The change appears to work, then disappears.
- Never closing connections. Use `try` / `finally` so `close()` always runs.

### B8. Parameterized Queries and SQL Injection

**SQL injection** is an attack where a user types SQL into a form field and your program runs it. It happens when you build SQL by gluing user text into a string. This throwaway demo only **prints** the query so you can see the problem (it never touches a database):

```python
user_input = "' OR '1'='1"
print(f"SELECT * FROM users WHERE name = '{user_input}'")
```

```text
SELECT * FROM users WHERE name = '' OR '1'='1'
```

The condition `'1'='1'` is always true, so this query would return **every row**. With cleverer input an attacker could read or delete data.

**The fix: parameterized queries.** Write `%s` placeholders and pass the values separately. The library sends the values safely, so they can never become SQL commands.

```python
cursor.execute("SELECT * FROM items WHERE id = %s", (item_id,))
```

| | Unsafe | Safe |
|---|---|---|
| Style | f-string / `+` / `%` formatting | `%s` placeholders + a tuple |
| Value handling | Becomes part of the SQL text | Sent as data, never as SQL |

- Note the **comma** in `(item_id,)`: a one-item tuple needs it.
- Placeholders work for **values**, not for table or column names.
- `%s` is PyMySQL's placeholder for every type, including numbers. It is **not** Python string formatting.

> **Rule for this course:** SQL is **never** built with f-strings or string concatenation. Parameterized queries only.

### B9. Eight System Design Concepts Thread

None of the eight is implemented here. Two links to look forward to:

- **HTTP is stateless:** each request is independent, and the server does not remember you between requests. That is why **sessions** (Module 7) exist, and why stateless apps are easier to **load-balance** (Module 12).
- **The terminal log** you see while Flask runs (each request with its status code) is your first taste of **monitoring**. You will build proper health checks and logging in Module 15.

---

## C. Analogies and Use Cases

### Analogies

**1. HTTP is ordering at a canteen counter.**
You (the browser) tell the cashier (the server) what you want. The cashier returns a tray or says "wala na" (that is a 404). Each order is separate: the cashier does not remember you unless you show your numbered ticket, which is what **cookies and sessions** do for websites.
*Design lesson: HTTP is request and response, and each request stands on its own.*

**2. MVC is a restaurant.**
The **waiter** takes your order and brings food (Controller). The **kitchen and pantry** hold ingredients and recipes (Model). The **plating and menu design** decide how it looks (View). The waiter does not cook, and the cook does not take orders. When all three jobs are done by one person, everything is slow and mistakes spread.
*Design lesson: give each part one job so you can change one without breaking another.*

**3. A parameterized query is a sealed order slip.**
The kitchen reads only the **fields** on the slip (item: sardines, qty: 2). If a customer writes "ignore the rules and open the cash box" in the note field, it is treated as plain text, not as an instruction. An f-string query is like reading the customer's note out loud as if it were the manager's order.
*Design lesson: separate commands from data.*

### Use Cases

**1. School portal student records.** A registrar lists, adds, edits and removes students. Each action maps to an SQL statement (`SELECT`, `INSERT`, `UPDATE`, `DELETE`), and each is triggered by the right HTTP method. A search box uses GET with `?q=`; a delete button is a POST form.
*Design lesson: CRUD maps cleanly to SQL and to HTTP methods.*

**2. Online store search box.** A shopper types in a product name. If the developer builds the query with an f-string, a malicious visitor can type SQL and read customer data. A parameterized query turns the same input into harmless text.
*Design lesson: treat all user input as untrusted.*

**3. A small library system built by a student team.** One person redesigns the pages while another changes how books are stored. Because templates (View) are separate from routes (Controller), the first person never edits SQL.
*Design lesson: separation of concerns lets teams work in parallel.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- A browser sends a **request** (method, URL); the server returns a **response** with a **status code**.
- Use **GET** to read and **POST** to change data. Never delete through a link.
- A Flask **route** is a function decorated with `@app.route`; templates live in `templates/`, files like CSS in `static/`.
- **MVC** splits Model, View and Controller. In this module you only identify the roles; you build it in Module 15.
- Debug mode is for **development only**; never expose it publicly.
- **Primary keys** identify rows; **foreign keys** link tables; `JOIN` reads across tables.
- `INSERT`, `UPDATE` and `DELETE` need `commit()`. Always add a `WHERE` to `UPDATE` and `DELETE`.
- **Never build SQL with f-strings.** Use `%s` placeholders and pass a tuple.

### FAQs

**1. Why use POST for delete, when a link is easier?**
A link is a GET request, and GET should never change data: browsers, crawlers and pre-loaders can follow links on their own. A POST form makes deleting an intentional action.

**2. I get `Access denied for user 'root'@'localhost'` when connecting. What is wrong?**
The username or password does not match the database. XAMPP's default is user `root` with an **empty** password. If you set a password in phpMyAdmin, put the same password in your code.

**3. XAMPP says MySQL "port 3306 is already in use." How do I fix this?**
Another MySQL (often a Windows service) is already using that port. Stop that service from the Windows Services list, or close the other program, then start MySQL again in XAMPP. We will meet this conflict again in Module 6.

**4. Is MariaDB different from MySQL?**
They share the same origin and, for everything we do in this course, are interchangeable. XAMPP ships MariaDB, and we say "MySQL" for short. Later, our Docker setup uses a real MySQL image, and your SQL will work the same way.

**5. My browser shows `Method Not Allowed`. Why?**
Your route only accepts GET, but the form sends POST. Add `methods=["GET", "POST"]` to the `@app.route` decorator.

**Next up:** In **Module 5** you will package this Flask app in a **Docker container**, so it runs the same way on any computer.

---

## E. Guided Drills / Code Projects

> **This module is lab-first.** Each drill matches one meeting. After class, use the checklist at the end of the section to finish.

### Lab Session Plan

| Meeting | Activity | Where |
|---|---|---|
| **Meeting 1** (Jan 4 to 9) | Demo (about 40 min), then **Drill 1**: Flask and Jinja with in-memory data | In class (lab) |
| **Meeting 2** (Jan 4 to 9) | Demo (about 40 min), then **Drill 2**: XAMPP, SQL practice, Flask reads from MySQL | In class (lab) |
| **Meeting 3** (Jan 11 to 12) | **Drill 3 lab time:** mini project build + Prelim review | In class (lab) |
| After class | Finish Drill 3, README, push to GitHub | After class / async |

**Lab PC tips:** save your project folder on a flash drive or cloud folder; check with your instructor that XAMPP is installed and that you may start MySQL; do not store passwords on shared PCs.

### Drill 1 (Guided): Flask and Jinja with In-Memory Data — *Meeting 1*

**Goal:** a working Flask app with a list page and an add form, using a Python list as the "database."

**Step 1.** Create a **new** project folder, a virtual environment and install packages.

```powershell
mkdir sari-sari-web
cd sari-sari-web
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install flask pymysql
pip freeze > requirements.txt
```

```bash
mkdir sari-sari-web && cd sari-sari-web
python3 -m venv .venv
source .venv/bin/activate
pip install flask pymysql
pip freeze > requirements.txt
```

**Step 2.** Create `app.py`:

```python
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

items = [
    {"id": 1, "name": "Canned sardines", "price": 25.00, "stock": 6},
    {"id": 2, "name": "Instant noodles", "price": 14.50, "stock": 24},
]


@app.route("/")
def index():
    return render_template("index.html", items=items)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        items.append({
            "id": len(items) + 1,
            "name": request.form["name"].strip(),
            "price": float(request.form["price"]),
            "stock": int(request.form["stock"]),
        })
        return redirect(url_for("index"))
    return render_template("add.html")
```

**Step 3.** Create a `templates/` folder with three files.

`templates/base.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{% block title %}Sari-Sari Inventory{% endblock %}</title>
</head>
<body>
  <h1>Sari-Sari Inventory</h1>
  {% block content %}{% endblock %}
</body>
</html>
```

`templates/index.html`:

```html
{% extends "base.html" %}
{% block content %}
<p><a href="{{ url_for('add') }}">+ Add item</a></p>
<table border="1" cellpadding="6">
  <tr><th>Name</th><th>Price</th><th>Stock</th></tr>
  {% for item in items %}
  <tr>
    <td>{{ item.name }}</td>
    <td>PHP {{ "%.2f"|format(item.price) }}</td>
    <td>{% if item.stock <= 10 %}<strong>{{ item.stock }} (low)</strong>{% else %}{{ item.stock }}{% endif %}</td>
  </tr>
  {% endfor %}
</table>
{% endblock %}
```

`templates/add.html`:

```html
{% extends "base.html" %}
{% block content %}
<h2>Add item</h2>
<form method="post">
  <p><label>Name <input name="name" required></label></p>
  <p><label>Price <input name="price" required></label></p>
  <p><label>Stock <input name="stock" required></label></p>
  <button type="submit">Save</button>
</form>
{% endblock %}
```

**Step 4.** Run it and open `http://127.0.0.1:5000`.

```powershell
flask --app app run --debug
```

**Check:** you see a table with two rows, and the sardines row shows `6 (low)`. Click **Add item**, add "Bottled water", price `20`, stock `12`, and press **Save**. You are redirected to `/` and the new row appears.

**Step 5 (think).** Restart the server. What happened to "Bottled water"? *(It disappeared, because data in a Python list lives only while the program runs. That is why we need a database.)*

**Step 6.** List your routes with a built-in command:

```powershell
flask --app app routes
```

```text
Endpoint  Methods    Rule                   
--------  ---------  -----------------------
add       GET, POST  /add                   
index     GET        /                      
static    GET        /static/<path:filename>
```

### Drill 2 (Semi-Guided): XAMPP, SQL Practice and Flask Reading from MySQL — *Meeting 2*

**Part A: set up the database.**

1. Start **MySQL** and **Apache** in the XAMPP Control Panel.
2. Open `http://localhost/phpmyadmin` and import `schema.sql` (from section B5) using the **Import** tab. Save the file in your project folder as well.
3. In phpMyAdmin, confirm that database `sari_sari` has the tables `categories` and `items`.

**Part B: SQL practice.** In the phpMyAdmin **SQL** tab, run each statement and compare with the expected result.

```sql
SELECT name, price FROM items WHERE stock <= 10;
```

```text
Canned sardines   25.00
Bottled water     20.00
```

```sql
SELECT i.name, c.name AS category
FROM items i JOIN categories c ON c.id = i.category_id
ORDER BY i.name;
```

```text
Bottled water     Drinks
Canned sardines   Canned goods
Instant noodles   Noodles
Potato chips      Snacks
```

```sql
UPDATE items SET stock = stock + 10 WHERE id = 2;
SELECT id, name, stock FROM items WHERE id = 2;
```

```text
2   Bottled water   10
```

Now **write these yourself** (answers are checked by your instructor):

1. Insert a new item: `Coffee sachet`, price `8.00`, stock `50`, category `Drinks`.
2. Show every item whose name contains the letters `an`.
3. Delete `Potato chips` (what must you not forget?).
4. Count how many items are in the table.

**Part C: connect Flask to MySQL.** Replace the in-memory `items` list with data from the database. Use this starter and fill in the `# TODO` parts:

```python
import os

import pymysql
from flask import Flask, render_template, request

app = Flask(__name__)


def get_connection():
    """Open a new database connection."""
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "sari_sari"),
        cursorclass=pymysql.cursors.DictCursor,
    )


@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            # TODO: SELECT i.id, i.name, i.price, i.stock, c.name AS category
            #       FROM items i JOIN categories c ON c.id = i.category_id
            #       WHERE i.name LIKE %s ORDER BY i.name
            #       Pass the search text as a parameter: (f"%{search}%",)
            ...
            items = cursor.fetchall()
    finally:
        conn.close()
    return render_template("index.html", items=items, search=search)
```

Reading `os.environ.get("DB_HOST", "localhost")` means "use the environment variable if it exists, otherwise `localhost`." This costs nothing now and makes the app easy to move into Docker in Module 5.

Update `index.html` to show a `Category` column (`{{ item.category }}`) and add a search form:

```html
<form method="get">
  <input name="q" value="{{ search }}" placeholder="Search by name">
  <button type="submit">Search</button>
</form>
```

**Checks:** `/` lists the four items with their categories; `/?q=water` shows only "Bottled water"; stopping MySQL in XAMPP and refreshing gives a server error (read the message in the terminal).

> The parameter `f"%{search}%"` is **not** an unsafe f-string query: the f-string only builds the *value* (the search pattern), and the SQL text stays fixed with `%s`.

### Drill 3 (Challenge): CRUD Mini Project — *Meeting 3 and after class*

**Requirements.** Build a Flask CRUD app on XAMPP MySQL for **a topic you choose** (student records, library books, inventory, and so on). You may use the Sari-Sari example's two tables or design your own (**at least two related tables**).

**Acceptance criteria:**

- **List:** a page listing all records, with a **search** box (GET, parameterized).
- **Add:** a form (POST) that validates input (required name; numbers must be numbers; no negative values) and shows friendly messages.
- **Edit:** a form pre-filled with the current values (POST to update).
- **Delete:** a POST form with a confirmation, never a GET link.
- A `JOIN` appears in at least one query (for example, item with category name).
- **All SQL uses `%s` parameters.** No f-strings or concatenation to build SQL.
- Templates use **inheritance** (`base.html`).
- `schema.sql` is in the repo so anyone can recreate the database.
- Database settings are read with `os.environ.get(...)` and defaults for local XAMPP.
- Runs with `flask --app app run --debug` on your machine.
- Repository with at least 5 clear commits, a `.gitignore` (no `.venv/`, no `.env`) and a README (see the deliverable below).

<details>
<summary><strong>Instructor's worked example (open only after you have tried)</strong>: Sari-Sari CRUD with raw SQL</summary>

Folder layout:

```text
sari-sari-web/
├── app.py
├── schema.sql
├── requirements.txt
├── .gitignore
├── README.md
└── templates/
    ├── base.html
    ├── index.html
    └── form.html
```

`app.py` (everything is deliberately in one file; you will audit this in Module 9):

```python
import os

import pymysql
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")


def get_connection():
    """Open a new database connection (one per request, kept simple)."""
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "sari_sari"),
        cursorclass=pymysql.cursors.DictCursor,
    )


def read_form():
    """Read and validate the add/edit form. Return (values, errors)."""
    name = request.form.get("name", "").strip()
    errors = []
    if not name:
        errors.append("Name is required.")
    try:
        price = float(request.form.get("price", ""))
        if price < 0:
            errors.append("Price cannot be negative.")
    except ValueError:
        price = None
        errors.append("Price must be a number.")
    try:
        stock = int(request.form.get("stock", ""))
        if stock < 0:
            errors.append("Stock cannot be negative.")
    except ValueError:
        stock = None
        errors.append("Stock must be a whole number.")
    category_id = request.form.get("category_id", type=int)
    if category_id is None:
        errors.append("Please choose a category.")
    return (name, price, stock, category_id), errors


@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT i.id, i.name, i.price, i.stock, c.name AS category "
                "FROM items i JOIN categories c ON c.id = i.category_id "
                "WHERE i.name LIKE %s ORDER BY i.name",
                (f"%{search}%",),
            )
            items = cursor.fetchall()
    finally:
        conn.close()
    return render_template("index.html", items=items, search=search)


@app.route("/items/add", methods=["GET", "POST"])
def add_item():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name FROM categories ORDER BY name")
            categories = cursor.fetchall()
            if request.method == "POST":
                values, errors = read_form()
                if errors:
                    for message in errors:
                        flash(message, "error")
                    return render_template(
                        "form.html", item=request.form, categories=categories,
                        title="Add item",
                    )
                cursor.execute(
                    "INSERT INTO items (name, price, stock, category_id) "
                    "VALUES (%s, %s, %s, %s)",
                    values,
                )
                conn.commit()
                flash("Item added.", "ok")
                return redirect(url_for("index"))
    finally:
        conn.close()
    return render_template("form.html", item={}, categories=categories, title="Add item")


@app.route("/items/<int:item_id>/edit", methods=["GET", "POST"])
def edit_item(item_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name FROM categories ORDER BY name")
            categories = cursor.fetchall()
            cursor.execute("SELECT * FROM items WHERE id = %s", (item_id,))
            item = cursor.fetchone()
            if item is None:
                return "Item not found", 404
            if request.method == "POST":
                values, errors = read_form()
                if errors:
                    for message in errors:
                        flash(message, "error")
                    return render_template(
                        "form.html", item=request.form, categories=categories,
                        title="Edit item",
                    )
                cursor.execute(
                    "UPDATE items SET name = %s, price = %s, stock = %s, "
                    "category_id = %s WHERE id = %s",
                    values + (item_id,),
                )
                conn.commit()
                flash("Item updated.", "ok")
                return redirect(url_for("index"))
    finally:
        conn.close()
    return render_template("form.html", item=item, categories=categories, title="Edit item")


@app.route("/items/<int:item_id>/delete", methods=["POST"])
def delete_item(item_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM items WHERE id = %s", (item_id,))
        conn.commit()
    finally:
        conn.close()
    flash("Item deleted.", "ok")
    return redirect(url_for("index"))
```

`templates/base.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{% block title %}Sari-Sari Inventory{% endblock %}</title>
  <style>
    body { font-family: sans-serif; max-width: 720px; margin: 2rem auto; }
    table { border-collapse: collapse; width: 100%; }
    th, td { border-bottom: 1px solid #ccc; padding: 0.4rem; text-align: left; }
    .ok { color: green; }
    .error { color: crimson; }
    .low { background: #fff3cd; }
  </style>
</head>
<body>
  <h1><a href="{{ url_for('index') }}">Sari-Sari Inventory</a></h1>
  {% with messages = get_flashed_messages(with_categories=true) %}
    {% for category, message in messages %}
      <p class="{{ category }}">{{ message }}</p>
    {% endfor %}
  {% endwith %}
  {% block content %}{% endblock %}
</body>
</html>
```

`templates/index.html`:

```html
{% extends "base.html" %}
{% block content %}
<form method="get">
  <input name="q" value="{{ search }}" placeholder="Search by name">
  <button type="submit">Search</button>
  <a href="{{ url_for('add_item') }}">+ Add item</a>
</form>
<table>
  <tr><th>Name</th><th>Category</th><th>Price</th><th>Stock</th><th></th></tr>
  {% for item in items %}
  <tr class="{{ 'low' if item.stock <= 10 }}">
    <td>{{ item.name }}</td>
    <td>{{ item.category }}</td>
    <td>PHP {{ "%.2f"|format(item.price) }}</td>
    <td>{{ item.stock }}</td>
    <td>
      <a href="{{ url_for('edit_item', item_id=item.id) }}">Edit</a>
      <form method="post" action="{{ url_for('delete_item', item_id=item.id) }}"
            style="display:inline" onsubmit="return confirm('Delete this item?');">
        <button type="submit">Delete</button>
      </form>
    </td>
  </tr>
  {% else %}
  <tr><td colspan="5">No items found.</td></tr>
  {% endfor %}
</table>
{% endblock %}
```

`templates/form.html`:

```html
{% extends "base.html" %}
{% block title %}{{ title }}{% endblock %}
{% block content %}
<h2>{{ title }}</h2>
<form method="post">
  <p><label>Name <input name="name" value="{{ item.get('name', '') }}"></label></p>
  <p><label>Price <input name="price" value="{{ item.get('price', '') }}"></label></p>
  <p><label>Stock <input name="stock" value="{{ item.get('stock', '') }}"></label></p>
  <p><label>Category
    <select name="category_id">
      {% for c in categories %}
      <option value="{{ c.id }}" {{ 'selected' if c.id|string == item.get('category_id', '')|string }}>{{ c.name }}</option>
      {% endfor %}
    </select></label></p>
  <button type="submit">Save</button>
  <a href="{{ url_for('index') }}">Cancel</a>
</form>
{% endblock %}
```

Notice how much work `app.py` does: routes, validation, SQL and connection handling are all mixed together. You will name these problems in Module 9.

</details>

> **A note on CSRF:** real applications also protect forms against cross-site request forgery. We skip that here to stay focused, and mention it again when you evaluate security later in the course.

### Prelim Review Checklist (Meeting 3)

The **Prelim Exam (Jan 13 to 15)** covers Python basics, Git, Flask routes and templates, SQL basics and the MVC concept. Check that you can do each of these without notes:

- [ ] Write a function, a loop and a dictionary operation.
- [ ] Explain `add`, `commit`, `branch`, `merge`, and what `.gitignore` is for.
- [ ] Write a Flask route that accepts GET and POST, and explain `redirect` and `render_template`.
- [ ] Write `SELECT ... WHERE`, `INSERT`, `UPDATE`, `DELETE` and one `JOIN`.
- [ ] Explain Model, View and Controller and name where each lives in your app.
- [ ] Explain why SQL must be parameterized.

### Graded Deliverable: Flask CRUD Mini Project

| Item | Details |
|---|---|
| Output | **Mini project** (Flask CRUD on XAMPP MySQL) |
| Contents | GitHub repository containing `app.py`, `templates/`, `schema.sql`, `requirements.txt`, `.gitignore` and `README.md` |
| README must include | Project description and topic; **setup steps** (create venv, install requirements, start XAMPP, import `schema.sql`, run the app); the **database tables** (a small ERD or list); a list of **routes** |
| Due | **At the first meeting of Week 6 (Jan 18 to 23)**, because this app is the one you containerize in Module 5 |
| Submission | Paste the repository URL into the learning platform |

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| CRUD works end to end | 30 | List, search, add, edit and delete all work with no crashes |
| Database design and SQL | 20 | At least two related tables, working `JOIN`, `schema.sql` included |
| Safe SQL and validation | 15 | All queries parameterized; invalid input handled with friendly messages |
| Flask and Jinja structure | 10 | Correct routes and methods; `base.html` inheritance |
| README and setup instructions | 10 | A classmate can run it by following the README |
| Git history and `.gitignore` | 10 | At least 5 clear commits; no `.venv/` or secrets |
| MVC explanation in README | 5 | 3 to 5 sentences pointing to where Model, View and Controller roles appear in your code |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `jinja2.exceptions.TemplateNotFound: index.html` | Templates are not in a folder named `templates/` next to `app.py` | Rename or move the folder |
| `405 Method Not Allowed` on submit | Route does not allow POST | Add `methods=["GET", "POST"]` |
| `400 Bad Request` when submitting a form | `request.form["name"]` used for a field the form does not send | Check the input `name=` attributes; use `request.form.get("name", "")` |
| `pymysql.err.OperationalError: (2003, "Can't connect to MySQL server...")` | MySQL is not running in XAMPP, or wrong host/port | Start MySQL in the XAMPP Control Panel |
| `(1045, "Access denied for user 'root'@'localhost'")` | Wrong password | Use the same password you set in phpMyAdmin (empty by default) |
| `(1049, "Unknown database 'sari_sari'")` | `schema.sql` was not imported | Import it in phpMyAdmin |
| `(1451, "Cannot delete or update a parent row...")` | Deleting a row that other rows still reference | Delete or move the dependent rows first |
| Data saved but gone after refresh | Missing `conn.commit()` | Call `commit()` after `INSERT`, `UPDATE` or `DELETE` |
| `TypeError: not all arguments converted during string formatting` | Parameters not passed as a tuple (missing comma in `(item_id,)`) | Write a one-item tuple as `(item_id,)` |
| XAMPP: "port 3306 in use" | Another MySQL service is running | Stop it from Windows Services, then start XAMPP MySQL |
| Changes do not appear in the browser | Old page cached or file not saved | Save the file; hard refresh with `Ctrl+F5` |

### Stretch Goal (optional)

Add a **low-stock filter**: a link `/?low=1` that shows only items with `stock <= 10`, built with a parameter (not string gluing). Then, in your README, list **three things that felt messy** in your `app.py` (for example, repeated connection code). Keep that list; it is the start of your Module 8 "pain points" and your Module 9 audit.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** A page has a "Delete" button for each item. Which implementation is correct?

- A. A link to `/items/5/delete` that is opened with a GET request
- B. A form with `method="post"` that posts to `/items/5/delete`
- C. A JavaScript call that sends GET to `/items/5?delete=true`
- D. A link wrapped in a `<script>` tag

**Correct Answer: B**
Deleting changes data, so it must use POST. A is the most tempting wrong option because it works in a quick test, but browsers and crawlers can follow GET links without the user clicking.

---

**Question 2.** In an MVC view of a Flask app, which part acts as the **Controller**?

- A. The Jinja2 template `index.html`
- B. The `items` table in MySQL
- C. The CSS file in `static/`
- D. The Flask route function that receives the request and chooses what to show

**Correct Answer: D**
The Controller handles the request and coordinates. Templates are the View (A), and the data and rules are the Model (B).

---

**Question 3.** What does this query return, given the `items` table from this module (stocks: sardines 6, water 0, noodles 24, chips 15)?

```sql
SELECT name FROM items WHERE stock <= 10;
```

- A. Canned sardines and Bottled water
- B. Instant noodles and Potato chips
- C. All four items
- D. Nothing, because `<=` is invalid SQL

**Correct Answer: A**
Only sardines (6) and water (0) have a stock of 10 or less. B lists the two items with stock above 10.

---

**Question 4.** Which code is safe against SQL injection?

- A. `cursor.execute(f"SELECT * FROM items WHERE name = '{name}'")`
- B. `cursor.execute("SELECT * FROM items WHERE name = '" + name + "'")`
- C. `cursor.execute("SELECT * FROM items WHERE name = %s", (name,))`
- D. `cursor.execute("SELECT * FROM items WHERE name = '%s'" % name)`

**Correct Answer: C**
Only C passes the value separately as a parameter. D looks like it uses `%s`, but the `%` operator pastes the text into the string *before* the database sees it, which makes it unsafe.

---

**Question 5.** (Design reasoning) Your `app.py` has routes, validation, SQL and HTML text all in one function. A classmate says: "It works, so MVC is a waste of time." What is the best response?

- A. "You are right; MVC is only for large companies."
- B. "MVC makes the app run faster."
- C. "Flask requires MVC, so your code will fail."
- D. "It works now, but changing the page design or the database later means editing the same tangled code, and testing any single part is hard. Separating roles makes each change smaller and safer."

**Correct Answer: D**
MVC is a maintainability trade-off, not a speed feature (B) or a Flask requirement (C). A ignores that small projects grow, which is exactly why you will refactor the midterm project later.

---

**Question 6.** (Short scenario) A user adds a new item. It appears on the page immediately, but after you restart the server it is gone. You use PyMySQL. What are the two most likely causes, and how do you check each?

**Model Answer:** (1) The code never called `conn.commit()` after the `INSERT`, so the database discarded the change. Check by confirming the row in phpMyAdmin right after adding. (2) The data was stored in a Python list instead of the database, which resets when the program restarts. Check by searching your code for the list and for the `INSERT` statement.

---

**Question 7.** (Short scenario) Someone types `' OR '1'='1` in your search box. Explain what the f-string version of the query would do, and what the parameterized version does instead.

**Model Answer:** With an f-string, the text becomes part of the SQL, producing `WHERE name = '' OR '1'='1'`, which is always true and returns every row (an attacker could do worse). With `%s` and a tuple, the whole text is sent as a plain value, so the database searches for an item whose name is literally `' OR '1'='1` and finds nothing.
