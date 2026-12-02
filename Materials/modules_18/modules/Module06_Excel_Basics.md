# Module 6: Excel Basics

**Week 6 · Jan 18–23, 2027 · 2 sessions (S9–S10)** · Tool: Excel

---

## A. Lesson Preview & Review

You can now create professional Word documents. Next you organise and calculate data in Excel, the tool used for lists, attendance, payroll, and inventory.

**By the end you can:**
- Tell a workbook from a worksheet and name the parts of the window
- Enter data and use AutoFill
- Write formulas with `=SUM`, `AVERAGE`, `COUNT`, `MIN`, `MAX`, `IF`
- Use relative and absolute references (`$A$1`)
- Format a staff list and calculate pay

---

## B. Main Lesson

### S9 – Window, Cells, AutoFill

#### What is Excel?
A spreadsheet program for organising data, calculating, charting and analysing.

#### Workbook vs worksheet
| Term | Meaning |
|------|---------|
| **Workbook** | The whole Excel file (`.xlsx`) |
| **Worksheet** | One page (tab) inside the workbook (Sheet1, Sheet2…) |

#### Parts of the window
- **Name Box** – shows the selected cell address (B5)
- **Formula Bar** – shows/edits cell content
- **Column letters / row numbers**, **sheet tabs** at the bottom, **Status bar** (shows Sum/Average of selected cells)

#### Cells, rows, columns
- **Cell** = one box (B5); **Row** = horizontal (1, 2, 3); **Column** = vertical (A, B, C)
- Select a row/column by clicking its header. Insert: right-click header → **Insert**. Delete: right-click → **Delete**.
- Adjust width: double-click the border between column letters.

#### Navigation and selection
| Action | How |
|--------|-----|
| Next cell down / right | Enter / Tab |
| Back | Shift+Enter / Shift+Tab |
| Jump to the edge of data | Ctrl + Arrow |
| Go to A1 | Ctrl+Home |
| Select a range | Click, then Shift+click |
| Select all | Ctrl+A |

#### Entering data and AutoFill
- Text aligns left; numbers align right. Press **Esc** to cancel an entry.
- **AutoFill:** type `Mon`, drag the **fill handle** (small square at the bottom-right of the cell) → Tue, Wed… Type `1` and `2`, select both, drag → 3, 4, 5…
- Format numbers via Home → Number (Currency, Accounting, %, Date).

### S10 – Formulas and Functions

All formulas start with **`=`**.

| Formula | Does |
|---------|------|
| `=A2*B2` | Multiplies (Days × Rate) |
| `=SUM(D2:D6)` | Adds a range (AutoSum **Alt + =**) |
| `=AVERAGE(D2:D6)` | Average |
| `=COUNT(B2:B6)` | Counts numeric cells |
| `=MIN(D2:D6)` / `=MAX(D2:D6)` | Smallest / largest |
| `=IF(B2>=75,"Pass","Fail")` | Makes a decision |

#### IF – the decision function
```
=IF(logical_test, value_if_true, value_if_false)
=IF(B2>=22,"Full attendance","Check attendance")
```
Text in a formula goes in **"quotes"**.

#### Relative vs absolute references
| Type | Example | Behaviour when copied |
|------|---------|----------------------|
| Relative | `A1` | Changes (A1 → A2 → A3) |
| Absolute | `$A$1` | Never changes |
| Mixed | `$A1` or `A$1` | Locks column or row only |

Press **F4** while editing a formula to cycle the `$` signs.  
*Example:* `=B2*$F$1` – every row multiplies by the tax rate stored in F1.

### Quick Cheatsheet
| Task | How |
|------|-----|
| Start a formula | `=` |
| AutoSum | Alt + = |
| Copy a formula down | Drag fill handle or double-click it |
| Lock a reference | F4 |
| Format as currency | Home → Number → Currency |
| Freeze header row | View → Freeze Panes → Freeze Top Row |
| Rename sheet | Double-click the sheet tab |

---

## C. Analogies and Use Cases

**Analogy:** A spreadsheet is a super-powered calculator that never forgets the steps.

**Office use:** Staff lists, attendance sheets, simple payroll (days × rate), inventory counts.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- Every formula begins with `=`.
- Use **cell references**, not typed numbers, so results update.
- The **fill handle** copies formulas quickly.
- Use `$` when a reference must stay fixed.

**FAQs**
1. **My formula shows as text.** The `=` is missing or the cell is formatted as Text.
2. **I see `####`.** The column is too narrow – widen it.
3. **I see `#DIV/0!`.** You divided by zero or an empty cell.
4. **I see `#NAME?`.** A function is misspelled.
5. **Why does the answer change when I copy?** The reference is relative – use `$`.

---

## E. Step-by-Step Practice Guide

**Goal:** Build a staff payroll list with formulas. **Time:** 45 minutes across S9–S10.

### Part 1 – Set up (S9)
1. Open **Excel** → **Blank workbook** → save as `Surname_Activity5` to OneDrive.
2. Double-click the sheet tab → rename it `Payroll`.
3. Type in row 1: A1 `Name`, B1 `Position`, C1 `Days Worked`, D1 `Daily Rate`, E1 `Total Pay`, F1 `Status`.
4. Enter 6 staff:

| Name | Position | Days Worked | Daily Rate |
|------|----------|-------------|------------|
| Ana Reyes | Manager | 22 | 900 |
| Ben Cruz | Cashier | 20 | 600 |
| Carla Dizon | Clerk | 22 | 550 |
| Dan Uy | Driver | 18 | 580 |
| Ella Tan | Encoder | 21 | 520 |
| Felix Go | Guard | 15 | 500 |

### Part 2 – Format (S9)
1. Select A1:F1 → **Bold**, fill color, **Center**.
2. Double-click the borders between column letters to **AutoFit**.
3. Select D2:E8 → **Home → Number → Accounting** (or Currency).
4. Select A1:F7 → **Borders → All Borders**.
5. **View → Freeze Panes → Freeze Top Row**.

### Part 3 – AutoFill practice (S9)
1. In H1 type `Week`; H2 type `Week 1`; drag the fill handle down to H6 → Week 2…Week 5.
2. In I2 type `Mon`; drag the handle right to reach `Fri` ✔. (Delete these cells afterwards.)

### Part 4 – Formulas (S10)
1. Click **E2** → type `=C2*D2` → Enter.
2. Click E2 → double-click the **fill handle** to copy the formula down to E7.
3. Click **E8** → press **Alt + =** → Enter (total payroll).
4. In row 10 add labels (A10 `Average Pay`, A11 `Highest Pay`, A12 `Lowest Pay`, A13 `Staff Count`).
5. In B10 `=AVERAGE(E2:E7)`; B11 `=MAX(E2:E7)`; B12 `=MIN(E2:E7)`; B13 `=COUNT(E2:E7)`.

✔ **Check:** E2 should show 19,800; the total in E8 is the sum of all six totals.

### Part 5 – IF and absolute reference (S10)
1. In **F2** type `=IF(C2>=22,"Full","Check")` → copy down.
2. In H1 type `Bonus Rate`; in H2 type `0.05`.
3. In **G1** type `Bonus`; in **G2** type `=E2*$H$2` → copy down to G7.
4. Check that G3 shows `=E3*$H$2` (the `$H$2` stays fixed).

### Part 6 – Save and submit
1. **Ctrl+S**, then submit `Surname_Activity5.xlsx` in Assignments.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| Formula shows text | Remove apostrophe/Text format; start with `=` |
| Result is 0 | Cells contain text numbers – retype or Convert to Number |
| Fill handle won't drag | File → Options → Advanced → Enable fill handle |
| `#NAME?` | Check function spelling and quotes |

---

## F. Skill-Building Check

1. What must every formula begin with? **=**
2. Which function adds a range? **SUM**
3. What is the small square at the bottom-right of a cell? **Fill handle**
4. What does `$A$1` do? **Keeps the reference fixed when copied (absolute).**
5. Which formula returns Pass or Fail based on a score in B2? **`=IF(B2>=75,"Pass","Fail")`**
6. True or False: A workbook can have many worksheets. **True**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Excel functions hub (IF, XLOOKUP, VLOOKUP and more)](https://support.microsoft.com/en-us/topic/65f504d8-160b-4a05-ac30-46fbd5227a52)

**Video tutorials and guides**
- [Kevin Stratvert – Excel Formulas & Functions step-by-step](https://kevinstratvert.com/2025/06/09/excel-tutoring-for-beginners-learn-formulas-functions-step-by-step/)
- [Kevin Stratvert – Excel for Beginners course (Udemy)](https://www.udemy.com/course/excel-for-beginners-kevin-stratvert/)

> **Note:** The Udemy course page is a full course for those who want to go deeper. I could not confirm whether it is free, so check before recommending it to students. I did not find a Microsoft Support page for AutoFill or `$` references in my searches.
