# Module 7: Excel Data Tools

**Week 7 · Jan 25–30, 2027 · 2 sessions (S11–S12)** · Tool: Excel

---

## A. Lesson Preview & Review

You can write basic formulas. Now you sort, filter, summarise, and highlight data automatically, the tools that turn a simple list into a smart office workbook.

**By the end you can:**
- Use COUNTIF, SUMIF and a lookup (XLOOKUP / VLOOKUP)
- Sort and filter data
- Format a range as a Table
- Create drop-down lists (Data Validation)
- Apply Conditional Formatting

---

## B. Main Lesson

### S11 – COUNTIF, SUMIF, Lookups, Sort and Filter

#### Conditional functions
| Function | Purpose | Example |
|----------|---------|---------|
| `COUNTIF(range, criteria)` | Count cells that match | `=COUNTIF(C2:C31,"Present")` |
| `SUMIF(range, criteria, sum_range)` | Add only matching rows | `=SUMIF(B2:B20,"Sales",E2:E20)` |

Criteria can be text (`"Absent"`), a number (`">=75"`), or a cell reference (`A15`).

#### Lookups
**XLOOKUP** (Microsoft 365 / Excel 2021+):
```
=XLOOKUP(lookup_value, lookup_array, return_array, "Not found")
=XLOOKUP(A2, Staff[ID], Staff[Name], "Not found")
```
**VLOOKUP** (classic):
```
=VLOOKUP(lookup_value, table_array, col_index_num, FALSE)
```
- The lookup value must be in the **first column** of the table array.
- Always use `FALSE` (exact match).
- `#N/A` = the value was not found (check spelling, extra spaces, FALSE).

#### Sorting
**Data → Sort A→Z / Z→A**, or **Data → Sort** for multi-level sorting (e.g., Department, then Name).  
> Select the **whole table** (or click one cell inside it) before sorting so rows stay together.

#### Filtering
**Data → Filter** (Ctrl+Shift+L) adds drop-down arrows. Filter by text, number or color. **Clear** to show everything again.

### S12 – Tables, Validation, Conditional Formatting

#### Format as Table
Click inside the data → **Ctrl+T** (or Home → Format as Table). Benefits: automatic filters, banded rows, auto-expanding ranges, structured references like `Staff[Name]`. Name it under **Table Design → Table Name**.

#### Data Validation (drop-down lists)
1. Select cells → **Data → Data Validation**.
2. Allow: **List**.
3. Source: type `Present,Absent,Late` or select a range.
4. Optional **Error Alert** tab: Stop message.

#### Conditional Formatting
**Home → Conditional Formatting**
- **Highlight Cells Rules** – Greater Than, Text that Contains, Equal To…
- **Top/Bottom Rules**, **Data Bars**, **Color Scales**, **Icon Sets**
- **New Rule → Use a formula** for custom conditions

### Quick Cheatsheet
| Task | Formula / Location |
|------|--------------------|
| Count matches | `=COUNTIF(range,"text")` |
| Conditional sum | `=SUMIF(range,"criteria",sum_range)` |
| Modern lookup | `=XLOOKUP(A2,Staff[ID],Staff[Name])` |
| Classic lookup | `=VLOOKUP(A2,A:D,2,FALSE)` |
| Filter on/off | Ctrl+Shift+L |
| Create table | Ctrl+T |
| Drop-down list | Data → Data Validation → List |
| Highlight rule | Home → Conditional Formatting |

---

## C. Analogies and Use Cases

**Analogy:** Conditional formatting is a highlighter that works by itself when the numbers change. A lookup is like finding a name in a phone book and reading the number next to it.

**Office use:** Attendance summaries, payroll that flags missing rates, staff directories that fetch a department from an ID.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- COUNTIF and SUMIF summarise data automatically.
- Tables give automatic filtering and structured references.
- Data Validation reduces typing errors.
- Conditional formatting makes problems stand out.

**FAQs**
1. **XLOOKUP or VLOOKUP?** Learn both. XLOOKUP needs Excel 2021/365; VLOOKUP works everywhere.
2. **VLOOKUP gives #N/A.** Lookup value not in first column, a typo, extra space, or missing FALSE.
3. **Can the list come from another sheet?** Yes – select the range in the Source box.
4. **My sort scrambled the data.** Undo (Ctrl+Z) and select the whole table before sorting.

---

## E. Step-by-Step Practice Guide

**Goal:** Build an Attendance Tracker. **Time:** 60 minutes across S11–S12.

### Part 1 – Enter the data
1. New workbook → save `Surname_Activity6`. Rename Sheet1 to `Attendance`.
2. Headers in A1:D1: `Name`, `Department`, `Date`, `Status`.
3. Enter at least **15 rows** (5 people × 3 dates). Leave Status blank for now; Department values: `Admin`, `Sales`, `Logistics`.

### Part 2 – Format as a Table (S12)
1. Click inside the data → **Ctrl+T** → tick **My table has headers** → OK.
2. **Table Design → Table Name** → type `Attend`.
3. Pick a table style you like.

### Part 3 – Data Validation drop-downs
1. Select the **Status** column cells (not the header).
2. **Data → Data Validation → Allow: List → Source:** `Present,Absent,Late` → OK.
3. Select the **Department** column → create another list: `Admin,Sales,Logistics`.
4. Fill in statuses using the drop-down arrows.

✔ **Check:** Typing "Sick" in Status shows an error message.

### Part 4 – Conditional formatting
1. Select the Status column → **Home → Conditional Formatting → Highlight Cells Rules → Equal To…**
2. Type `Absent` → **Light Red Fill with Dark Red Text**.
3. Repeat: `Late` → Yellow Fill; `Present` → Green Fill.

### Part 5 – COUNTIF summary (S11)
1. In G1 type `Summary`. G2 `Present`, G3 `Absent`, G4 `Late`.
2. H2: `=COUNTIF(D2:D16,"Present")`; H3 `=COUNTIF(D2:D16,"Absent")`; H4 `=COUNTIF(D2:D16,"Late")`.
3. Add `=COUNTIF(B2:B16,"Sales")` to count Sales rows.

### Part 6 – SUMIF and lookup
1. Create a second sheet `Rates` with columns `Department`, `Daily Rate` (Admin 700, Sales 600, Logistics 550).
2. In Attendance, add column E `Rate`. In E2 (in the table): `=XLOOKUP([@Department],Rates!A:A,Rates!B:B,"Not found")`  
   *(If XLOOKUP is not available:* `=VLOOKUP([@Department],Rates!A:B,2,FALSE)`.)
3. Add `=SUMIF(Attend[Status],"Present",Attend[Rate])` to total pay for present days.

### Part 7 – Sort and Filter
1. Click the filter arrow on **Department** → tick only **Sales** → OK. Observe the rows.
2. **Clear Filter**. Sort by **Name A→Z** using the arrow.
3. **Data → Sort** → add levels: Department then Name.

### Part 8 – Submit
Save and turn in `Surname_Activity6.xlsx`.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| Drop-down not showing | Select the cell and check "In-cell dropdown" is ticked |
| COUNTIF returns 0 | Check spelling – "Present" must match exactly |
| Lookup #N/A | Check for spaces; use FALSE; same spelling |
| Table won't extend | Type directly under the last row |

---

## F. Skill-Building Check

1. Which feature creates automatic drop-down lists? **Data Validation**
2. What does `FALSE` mean in VLOOKUP? **Exact match**
3. Which shortcut converts data to a Table? **Ctrl+T**
4. Which function counts how many cells say "Absent"? **COUNTIF**
5. Where do you find Conditional Formatting? **Home tab**
6. True or False: Select the whole table before sorting so rows stay together. **True**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Create a drop-down list (Data Validation)](https://support.microsoft.com/excel/get-started/create-a-drop-down-list)
- [Excel functions hub (IF, XLOOKUP, VLOOKUP and more)](https://support.microsoft.com/en-us/topic/65f504d8-160b-4a05-ac30-46fbd5227a52)

**Video tutorials and guides**
- [Kevin Stratvert – XLOOKUP in Excel Step-by-Step](https://kevinstratvert.com/2025/01/23/xlookup-in-excel-step-by-step-tutorial/)
- [Kevin Stratvert – Excel Formulas & Functions step-by-step](https://kevinstratvert.com/2025/06/09/excel-tutoring-for-beginners-learn-formulas-functions-step-by-step/)

> **Note:** No dedicated source found yet for *Conditional Formatting* or *Sort & Filter*; Kevin's Excel formulas tutorial and his Excel for Beginners course touch on them.
