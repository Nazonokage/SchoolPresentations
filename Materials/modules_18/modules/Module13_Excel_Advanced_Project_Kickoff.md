# Module 13: Excel Advanced + Project Kickoff

**Week 13 · Mar 8–13, 2027 · 2 sessions (S20–S21)** · Tools: Access + Excel · **Pre-Final recap** · Assignment 3 due in S21 (before Pre-Final Exam Mar 15–17) · **Project kickoff**

---

## A. Lesson Preview & Review

Analyse data more deeply with PivotTables, subtotals and Text to Columns, bring Access data into Excel, then start the final project.

**By the end you can:**
- Export Access data to Excel
- Create and adjust a PivotTable
- Use Subtotals and Text to Columns
- Review Access + Excel advanced skills
- Understand the "Office in a Folder" project brief

---

## B. Main Lesson

### S20 – Export to Excel, PivotTables, Subtotals, Text to Columns

#### Export Access data to Excel
1. In Access, select the table or query.
2. **External Data → Excel** → browse/name → choose "Export data with formatting and layout" if desired → OK.
3. Open the new `.xlsx` and **Ctrl+T** to make it a Table.

#### PivotTables
A PivotTable **summarises** data without changing it.
1. Click inside the data (or Table) → **Insert → PivotTable** → New Worksheet → OK.
2. Drag fields into four areas:

| Area | Use |
|------|-----|
| **Rows** | Categories listed down (Department) |
| **Columns** | Categories across (Position) |
| **Values** | Numbers summarised (Sum of DailyRate) |
| **Filters** | Page-level filter (HireYear) |

3. Change calculation: click the field in Values → **Value Field Settings** → Sum / Count / Average / Max / Min.
4. **Refresh** after changing source data (right-click → Refresh, or Data → Refresh All).
5. Format: **PivotTable Design** for styles; right-click numbers → **Number Format**.
6. **Insert → PivotChart** to chart it.

#### Subtotals
Add subtotals to a **sorted** list.
1. **Sort** by the grouping column (Department).
2. **Data → Subtotal** → At each change in: Department; Use function: Sum; Add subtotal to: DailyRate → OK.
3. Use the outline buttons **1, 2, 3** (left) to collapse or expand levels.
4. To remove: Data → Subtotal → **Remove All**.
> Subtotals do not work inside an Excel **Table** – convert to range first (Table Design → Convert to Range).
> If a list already has Subtotals, **remove them (Data → Subtotal → Remove All) before creating a PivotTable** from it. PivotTable source data needs one header row and no blank rows or columns.

#### Text to Columns
Splits one column into several.
1. Select the column (e.g., `Ana Reyes`).
2. **Data → Text to Columns** → **Delimited** → Next → choose delimiter (Space, Comma, Tab) → Next → Destination → Finish.
3. **Fixed width** splits by character position (e.g., codes).
> Insert empty columns to the right first so you don't overwrite data.

### S21 – Pre-Final Recap and Project Kickoff

#### Pre-Final recap (Access + Excel advanced)
- Tables, Primary Key, import, queries, forms, reports, export
- Export to Excel; PivotTable (Rows/Columns/Values/Filters); Subtotals; Text to Columns

#### Project: "Office in a Folder"
Each student or group sets up a small fictional office (clinic, registrar, small business) and submits:
| Tool | Deliverable |
|------|-------------|
| **Word** | Letterhead, memo or business letter, and a mail merge with a recipient list |
| **Excel** | Protected payroll or inventory sheet with formulas, validation and locked cells |
| **Access** | Records table with a form and a report |
| **PowerPoint** | Short presentation introducing the office with ≥ 1 Morph transition and a linked Excel chart |
| **Teams** | Everything submitted in Assignments with correct file names |

**Timeline:** kickoff S21 → work outside class and in S25 → checkpoint S26 → submission and presentations S27. Suggested rubric: 20% per tool (your teacher's rubric in Teams is official).

### Quick Cheatsheet
| Task | Where |
|------|-------|
| Export to Excel | Access → External Data → Excel |
| PivotTable | Insert → PivotTable |
| Refresh pivot | Right-click → Refresh |
| Subtotal | Data → Subtotal (sort first) |
| Text to Columns | Data → Text to Columns |
| Convert Table to range | Table Design → Convert to Range |

---

## C. Analogies and Use Cases

**Analogy:** A PivotTable is like re-arranging the same Lego bricks into different models instantly – the bricks (your data) never change.

**Office use:** Total payroll per department, headcount per position, sales per month, splitting "Surname, First Name" columns.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- PivotTables **do not alter** the original data – they only summarise it.
- Refresh a PivotTable when the source changes.
- Sort before Subtotal.
- Plan the project early: choose your office, list the five deliverables, set dates.

**FAQs**
1. **Pivot shows "Count" instead of "Sum".** Value Field Settings → Sum.
2. **New rows missing in the pivot.** Make the source a Table and Refresh.
3. **Subtotal option greyed out.** Convert the Table to a range.
4. **Text to Columns overwrote data.** Undo; insert blank columns first.
5. **Can I work in a group?** Follow your teacher's instructions in the project brief.

---

## E. Step-by-Step Practice Guide

**Goal:** Export Access data, build a PivotTable, use Subtotals and Text to Columns, then plan the project (basis for **Assignment 3**). **Time:** 70 minutes across S20–S21.

### Part 1 – Export Access data (S20)
1. Open `Surname_Activity10.accdb` → select table `Employees`.
2. **External Data → Excel** → file name `Surname_Activity11.xlsx` → OK → Close.
3. Open the file in Excel → rename the sheet `Data` → **Ctrl+T** (Table).
4. Add 5 more rows if needed (at least 15 total); make sure Departments repeat.

### Part 2 – Build a PivotTable
1. Click in the table → **Insert → PivotTable → New Worksheet → OK**.
2. Drag **Department** to **Rows**; **DailyRate** to **Values** (Sum).
3. Click **Sum of DailyRate** → **Value Field Settings → Average** → OK (see average rate per department).
4. Drag **Position** to **Columns** for a cross-tab.
5. Add a **Filter**: drag `Active` (or HireYear) to Filters.
6. Rename the sheet `Pivot`.

✔ **Check:** Change a rate in `Data`, then right-click the pivot → Refresh – numbers update.

### Part 3 – PivotChart
1. Click in the pivot → **PivotTable Analyze → PivotChart** → Column → OK.
2. Add a title; leave it for the PowerPoint chart (Module 16).

### Part 4 – Subtotals
1. Copy the `Data` sheet to a new sheet `Subtotals` (right-click tab → Move or Copy → Create a copy).
2. **Table Design → Convert to Range** → Yes.
3. Sort by Department A→Z.
4. **Data → Subtotal** → At each change: Department → Function: Sum → tick `DailyRate` → OK.
5. Click outline levels **1**, **2**, **3** to collapse/expand.

### Part 4b – Text to Columns
1. In a new sheet `Split`, type in A2:A6: `Reyes, Ana`, `Cruz, Ben`, `Dizon, Carla` …
2. Select A2:A6 → **Data → Text to Columns → Delimited → Next → Comma** (also tick Space) → Finish.
3. Add headings `Surname` / `First Name`.

### Part 5 – Pre-Final recap (S21)
1. Tick each item of the recap lists above.
2. Redo one step from memory (e.g., PivotTable) without notes.

### Part 6 – Project kickoff (S21)
1. Open the **project brief and rubric** in Teams.
2. Fill out this plan:

| Item | My choice |
|------|-----------|
| Office name | |
| Type of office | |
| Logo/colors | |
| Word: letter/memo/mail merge | |
| Excel: payroll or inventory | |
| Access: table/form/report | |
| PowerPoint: Morph + linked chart | |
| Group members (if any) | |

3. Create a folder `Surname_OfficeInAFolder` with sub-folders: `Word`, `Excel`, `Access`, `PowerPoint`.

### Part 7 – Assignment 3
Read Assignment 3 in Teams, do it, check it against the rubric, and turn in `Surname_Assignment3` before the Pre-Final window.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| Pivot field list missing | Click inside the pivot → PivotTable Analyze → Field List |
| "Reference isn't valid" | Make sure data has headings and no blank columns |
| Export has numbers as text | Format column in Excel as Number |
| Subtotals double-count | Remove old subtotals first |

---

## F. Skill-Building Check

1. Do PivotTables alter the original data? **No**
2. Which feature splits "Ana Reyes" into two columns? **Text to Columns**
3. What must you do before using Subtotals? **Sort by the grouping column.**
4. Which tab has PivotTable? **Insert**
5. True or False: You must Refresh a PivotTable after the source changes. **True**
6. Which tool exports Access data to Excel? **External Data → Excel**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/Excel/get-started/create-a-pivottable-to-analyze-worksheet-data)
- [Overview of PivotTables and PivotCharts](https://support.microsoft.com/en-us/Excel/overview-of-pivottables-and-pivotcharts)
- [Export data to Excel (Access)](https://support.microsoft.com/en-US/Access/export-data-to-excel)

**Video tutorials and guides**
- [Kevin Stratvert – How to Create Pivot Tables in Excel (with exercise workbook)](https://kevinstratvert.com/2022/10/10/how-to-create-pivot-tables-in-excel/)
- [Kevin Stratvert – Pivot Table Excel Step-by-Step Tutorial (2024)](https://kevinstratvert.com/2024/10/07/pivot-table-excel-step-by-step-tutorial/)
- [Kevin Stratvert – Pivot Table Excel Tutorial (rows, columns, values, filters, PivotCharts)](https://kevinstratvert.com/2021/08/19/pivot-table-excel-tutorial/)
- [Kevin Stratvert – Top 14 Pivot Table Tips & Tricks](https://kevinstratvert.com/2021/06/23/top-14-excel-pivot-table-tips-tricks-tutorial/)

> **Note:** Microsoft says PivotTables work on a *snapshot (cache)* of your data, so the original is never altered. It also advises to **remove Subtotals** (Data → Subtotal) from the source before creating a PivotTable, and the data should have a single header row with no empty rows or columns. I did not find a Microsoft or Kevin source for *Subtotals* and *Text to Columns* in my searches.
