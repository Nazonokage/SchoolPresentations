# Module 6: Excel Fundamentals – Data Entry, Formatting & Basic Formulas

---

## A. Lesson Preview & Review

You have finished the Word modules and the Prelim practical. Now we move to Excel — the tool office staff use for lists, calculations, attendance, and payroll.

In this module you will learn cells, rows, columns, navigation, data entry, formatting, and the most common formulas.

---

## B. Main Lesson

### What is Microsoft Excel?

Microsoft Excel is a spreadsheet program used for organizing data, performing calculations, creating charts, and analyzing information. It is built around a grid of **cells** arranged in **rows** and **columns**.

**What you can do with it:**
- Sort and filter lists
- Calculate totals, averages, and more
- Create charts and visual reports
- Build simple payroll or attendance trackers

### Cells, Rows, and Columns

- A **cell** is one individual box (example: B5). You type data into cells.
- A **row** is a horizontal group of cells (numbered 1, 2, 3…).
- A **column** is a vertical group of cells (lettered A, B, C…).

**To insert a new row:**
1. Select the entire row below where you want the new one.
2. Right-click → Insert.

**To insert a new column:**
1. Select the column to the right of where you want the new one.
2. Right-click → Insert.

### Navigation Shortcuts

| Action | How |
|--------|-----|
| Move one cell | Arrow keys |
| Move right | Tab |
| Move left | Shift + Tab |
| Move down | Enter |
| Move up | Shift + Enter |
| Select a range | Click first cell → hold Shift → click last cell |
| Select entire row | Click the row number |
| Select entire column | Click the column letter |

### Entering and Formatting Data

1. Click a cell and type. Press Enter to move down, Tab to move right.
2. Common formatting (Home tab):
   - Bold, font size, font color
   - Number formats (Currency, Percentage, Date, Accounting)
   - Alignment (left, center, right, wrap text)
   - Borders and fill color

**To format cells as currency/accounting:**
1. Select the cells.
2. Right-click → Format Cells → Number tab → Accounting or Currency → OK.
   Or use the $ button on the Home tab.

### Basic Formulas and AutoSum

All formulas start with `=`.

| Formula | What it does | Example |
|---------|--------------|---------|
| `=SUM(A1:A10)` | Adds a range | Total of cells A1 to A10 |
| `=AVERAGE(B2:B20)` | Average | Average of B2 to B20 |
| `=MIN(C1:C50)` | Smallest value | Lowest number |
| `=MAX(C1:C50)` | Largest value | Highest number |
| `=COUNT(A1:A20)` | Counts numbers | How many numeric entries |
| `=A2*B2` | Multiplication | Days × Rate |
| `=A2+B2` | Addition | Simple total |

**AutoSum (Σ):** Select a cell below a column of numbers → Home tab → AutoSum (or press Alt + =). Excel automatically suggests the SUM formula.

**Fill Handle / AutoFill:** After typing a formula (or a sequence like 1, 2, 3), hover the bottom-right corner of the cell until you see a thin black cross, then drag down or across. Excel copies the formula or continues the pattern.

**Useful modern features:**
- **AutoFill** – quickly fills sequential data (dates, numbers, text patterns)
- **Flash Fill** – detects patterns and fills the rest of a column automatically
- **Tables** – select your data and press Ctrl + T to turn it into a formatted Table with automatic filters and structured references

### Quick Cheatsheet – Excel Fundamentals

| Task | How |
|------|-----|
| Start a formula | Type `=` |
| Sum a column | `=SUM(A1:A20)` or click **AutoSum (Σ)** (Alt + =) |
| Average | `=AVERAGE(range)` |
| Count numbers | `=COUNT(range)` |
| Copy formula down | Drag the **fill handle** (small black cross) |
| Create a Table | Select data → **Ctrl + T** |
| Format as currency | Home → Number → Currency / Accounting |
| Bold / center | Home tab or Ctrl+B |
| Insert row/column | Right-click row/column header → Insert |
| Adjust column width | Double-click the boundary between column letters |
| Freeze header row | View → Freeze Panes → Freeze Top Row |

---

## C. Analogies and Use Cases

**Analogy:** A spreadsheet is like a giant calculator made of boxes. Each box (cell) can hold a number, text, or a formula that does math automatically.

**Office use cases:**
- Staff list with contact details
- Daily attendance tracker
- Simple payroll (days worked × daily rate)
- Inventory counts

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- Every formula begins with `=`.
- Use cell references (A1, B2) instead of typing numbers into formulas so results update automatically.
- The fill handle is your best friend for repeating formulas.
- Format numbers as Currency or Accounting for money.

**FAQs**

1. **Why does my formula show as text instead of calculating?**  
   You probably forgot the `=` at the beginning, or the cell is formatted as Text.

2. **What is the difference between SUM and just adding cells with +?**  
   SUM is cleaner and easier for long ranges. `=A1+A2+A3` works but becomes messy quickly.

3. **Can I use Excel on my phone?**  
   Yes, the Excel mobile app works for viewing and light editing. Complex formulas are easier on a computer.

4. **Should I use the web version or desktop?**  
   Both work for fundamentals. Desktop is better for advanced features later.

---

## E. Guided Drills

**Drill – Staff Pay Calculator**
1. Create a list with columns: Name, Days Worked, Daily Rate, Total Pay.
2. Enter data for at least 5 people.
3. In the Total Pay column write a formula that multiplies Days Worked × Daily Rate.
4. Use the fill handle to copy the formula.
5. Add a SUM at the bottom for total payroll.
6. Format the money columns as Currency or Accounting.
7. Save as `Surname_Module6_Drill.xlsx` and submit.

---

## F. Skill-Building Check

1. What must every Excel formula start with?  
   a) +  
   b) =  
   c) SUM  
   **Correct Answer:** b) =

2. Which function adds a range of numbers?  
   a) AVERAGE  
   b) SUM  
   c) MAX  
   **Correct Answer:** b) SUM

3. True or False: You should type the actual numbers into formulas instead of cell references.  
   **Correct Answer:** False

4. What is the small black cross at the bottom-right of a selected cell called?  
   a) Formula bar  
   b) Fill handle  
   c) Name box  
   **Correct Answer:** b) Fill handle
