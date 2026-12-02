# Module 11: Access Basics

**Week 11 · Feb 22–27, 2027 · 2 sessions (S16–S17)** · Tool: Access (desktop only)

---

## A. Lesson Preview & Review

Excel is great for calculations, but **Access** is better for storing and relating large amounts of records. This module introduces databases: tables, fields, records, primary keys, data entry, importing from Excel, and simple queries.

> Access is **not** available in the free web apps. Use the lab PCs or a desktop installation.

**By the end you can:**
- Explain what a relational database is
- Name the four main objects
- Create a table in Datasheet and Design view
- Set a Primary Key and data types
- Import an Excel list
- Run a simple query

---

## B. Main Lesson

### S16 – Database Basics, Tables, Fields, Primary Key

#### What is a database?
An organised collection of records. A **relational** database stores data in several related tables so information is entered once and linked where needed.

#### The four main objects
| Object | Purpose |
|--------|---------|
| **Table** | Stores the data (rows + columns) |
| **Query** | Asks questions / filters data |
| **Form** | Friendly screen for data entry |
| **Report** | Printable summary |

#### Vocabulary
| Term | Meaning | Excel equivalent |
|------|---------|------------------|
| Table | One set of data (Employees) | Worksheet |
| Field | One column (LastName) | Column heading |
| Record | One row (one employee) | Row |
| **Primary Key** | Field that uniquely identifies each record | — |

#### Creating a database
**File → New → Blank database** → name it → **Create** (`.accdb`). Click **Enable Content** if a security bar appears.

#### Data types
| Type | Use for |
|------|---------|
| **Short Text** | Names, addresses, ID codes (up to 255 characters) |
| **Long Text** | Notes |
| **Number** | Quantities, days |
| **Date/Time** | Birthdates, hire dates |
| **Currency** | Money |
| **Yes/No** | Active? Paid? |
| **AutoNumber** | Automatic unique ID (good primary key) |

#### Datasheet view vs Design view
- **Datasheet view**: looks like Excel; type data.
- **Design view**: define field names, data types, Primary Key, field properties (Field Size, Required, Default Value, Validation Rule).
Switch with **Home → View**.

#### Primary Key rules
Unique, never blank, never changes. Examples: `EmployeeID`. Click the field → **Table Design → Primary Key** (key icon).

#### Data entry tips
- Press **Tab** or **Enter** to move to the next field; records **save automatically** when you move to a new row.
- Do not leave empty rows between records.

### S17 – Import from Excel and Simple Queries

#### Import from Excel
1. **External Data → New Data Source → From File → Excel**.
2. Browse to the file → choose **Import the source data into a new table** → OK.
3. Tick **First Row Contains Column Headings** → Next.
4. Check each field's data type (fix in the wizard) → **Choose my own primary key** → pick `EmployeeID`.
5. Name the table → **Finish**.

*Prepare Excel first:* one header row, no merged cells, no blank rows, consistent data. **Close the Excel file before importing**; only the *results* of formulas are imported (not the formulas); a table can have at most 255 fields.

#### Simple queries
- **Create → Query Wizard → Simple Query Wizard** → pick the table and fields → Finish.
- Or **Create → Query Design**: add the table → double-click fields → in **Criteria**, type a condition (e.g., `"Sales"` under Department) → **Run** (red !).
- Examples of criteria: `"Sales"`, `>=500`, `Like "A*"`, `Between 1 And 10`.

### Quick Cheatsheet
| Task | Where |
|------|-------|
| New database | File → New → Blank database |
| New table | Create → Table |
| Design view | Home → View → Design View |
| Primary key | Table Design → Primary Key |
| Import Excel | External Data → New Data Source → From File → Excel |
| Create query | Create → Query Design |
| Run query | Query Design → Run |

---

## C. Analogies and Use Cases

**Analogy:** A table in Access is like a well-designed filing cabinet where every drawer (record) has the same labelled folders (fields).

**Office use:** Employee records, student lists, customer files, inventory, patient files.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- Always define a **Primary Key**.
- Choose the correct **data type** for each field.
- Import from a **clean** Excel list.
- A query shows only what you ask for; it does not change the table.

**FAQs**
1. **Why Access instead of Excel?** Access handles many related records, avoids duplicates, and has forms/reports.
2. **Can I use Access on the web?** No – desktop only.
3. **Import shows errors.** Check data types and remove blanks/merged cells in Excel.
4. **Did I need to click Save for every record?** No – records save automatically; tables/queries need Ctrl+S.

---

## E. Step-by-Step Practice Guide

**Goal:** Create an Employees table, import 10 rows from Excel and query one department. **Time:** 60–70 minutes across S16–S17.

### Part 1 – Create the database (S16)
1. Open **Access** → **Blank database** → name `Surname_Activity9` → **Create**.
2. Close the empty Table1 if it opened, or continue with it.

### Part 2 – Build a table in Design view
1. **Create → Table Design**.
2. Type fields and types:

| Field Name | Data Type |
|------------|-----------|
| EmployeeID | AutoNumber |
| FirstName | Short Text |
| LastName | Short Text |
| Department | Short Text |
| Position | Short Text |
| HireDate | Date/Time |
| DailyRate | Currency |
| Active | Yes/No |

3. Click **EmployeeID** → **Primary Key**.
4. Save the table as `Employees_Practice` (Ctrl+S).

### Part 3 – Enter data
1. **Home → View → Datasheet View**.
2. Type 3 records (Tab to move). Do not type the ID – AutoNumber fills it.

✔ **Check:** The ID increases 1, 2, 3 automatically.

### Part 4 – Prepare the Excel file (S17)
1. In Excel, create `Surname_EmployeesList.xlsx`: headings `EmployeeID`, `FirstName`, `LastName`, `Department`, `Position`, `HireDate`, `DailyRate`.
2. Enter **10 employees** (EmployeeID 101–110), at least 3 in `Sales`.
3. Save and **close** the file.

### Part 5 – Import into Access
1. In Access: **External Data → New Data Source → From File → Excel**.
2. Browse to the file; choose **Import the source data into a new table** → OK.
3. Tick **First Row Contains Column Headings** → Next → check data types (DailyRate → Currency, HireDate → Date/Time).
4. **Choose my own primary key** → `EmployeeID` → Next → name the table `Employees` → **Finish**. Skip saving import steps.

✔ **Check:** Open `Employees`; you see 10 rows with correct headings.

### Part 6 – Create a query
1. **Create → Query Design** → add `Employees` → **Close**.
2. Double-click `FirstName`, `LastName`, `Department`, `DailyRate`.
3. In the **Criteria** row under Department type `"Sales"`.
4. Click **Run**. Only Sales staff appear.
5. Save as `qry_SalesStaff`.
6. *(Extra)* New query with Criteria `>=550` under DailyRate.

### Part 7 – Submit
Close objects, **compact** if you like (Database Tools → Compact and Repair), and turn in `Surname_Activity9.accdb`.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| Import error "type conversion" | Fix data in Excel or set field type to Short Text |
| No Primary Key warning | Choose `EmployeeID` or let Access add ID |
| Query shows no rows | Check spelling of criteria and quotes |
| Can't edit a table | Close it from other views first |

---

## F. Skill-Building Check

1. What makes each record unique in a table? **Primary Key**
2. Which object is used to ask questions of the data? **Query**
3. Which data type should be used for money? **Currency**
4. True or False: In Access, records save automatically when you move to another row. **True**
5. Which tab imports data from Excel? **External Data**
6. What do you call one row in a table? **Record**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Import or link to data in an Excel workbook (Access)](https://support.microsoft.com/topic/a1952878-7c58-47b1-893d-e084913cc958)
- [Top 10 reasons to use Access with Excel (import, forms, reports, PDF)](https://support.microsoft.com/en-us/Excel/top-10-reasons-to-use-access-with-excel)
- [Move data from Excel to Access](https://support.microsoft.com/en-us/Excel/move-data-from-excel-to-access)

**Video tutorials and guides**
- [Kevin Stratvert – How to use Microsoft Access (Beginner Tutorial: tables, form, SQL, report)](https://kevinstratvert.com/2021/06/24/how-to-use-microsoft-access-beginner-tutorial/)
- [Kevin Stratvert – Access playlist (link from his video description)](https://youtube.com/playlist?list=PLlKpQrBME6xJ4Mxv00syl8iOSgL-GVLMG)

> **Note:** Microsoft's import page says: close the source workbook first (keeping it open can cause conversion errors), only the *results* of formulas are imported, and there is a limit of 255 columns per table.
