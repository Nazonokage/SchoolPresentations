# Module 7: Excel Intermediate – Logical Functions, Lookups, Validation & Conditional Formatting

---

## A. Lesson Preview & Review

You can already enter data and write basic SUM / AVERAGE formulas. In this module you add decision-making power with IF, COUNTIF, SUMIF, lookups, drop-down lists, and conditional formatting — the tools that turn a simple list into a smart office workbook.

---

## B. Main Lesson

### Logical and Conditional Functions

| Function | Purpose | Example |
|----------|---------|---------|
| `=IF(condition, value_if_true, value_if_false)` | Makes a decision | `=IF(B2>=75,"Pass","Fail")` |
| `=COUNTIF(range, criteria)` | Counts cells that meet a condition | `=COUNTIF(C2:C50,"Present")` |
| `=SUMIF(range, criteria, sum_range)` | Adds only the cells that meet a condition | `=SUMIF(A2:A50,"Sales",D2:D50)` |

### Lookups

**XLOOKUP** (modern, preferred in Microsoft 365 / Excel 2021+):
```
=XLOOKUP(lookup_value, lookup_array, return_array)
```

**VLOOKUP** (classic, still widely used):
```
=VLOOKUP(lookup_value, table_array, col_index_num, FALSE)
```
Always use `FALSE` (or 0) for exact match in office lists.

### Data Validation (Drop-down Lists)

1. Select the cells that should have the list.
2. **Data → Data Validation**.
3. Allow: List.
4. Source: type the items separated by commas, or select a range that contains the items.
5. Click OK.

Users can now only choose from the list — fewer typing errors.

### Conditional Formatting

1. Select the range.
2. **Home → Conditional Formatting**.
3. Popular rules:
   - Highlight cells greater than / less than a number
   - Color scales
   - Icon sets
   - Formula-based rules

Example: highlight all attendance values that say “Absent” in red.

### Quick Cheatsheet – Intermediate Excel

| Task | Formula / Location |
|------|--------------------|
| Simple decision | `=IF(A2>=60,"Pass","Fail")` |
| Count matches | `=COUNTIF(range,"text")` |
| Conditional sum | `=SUMIF(range,"criteria",sum_range)` |
| Modern lookup | `=XLOOKUP(A2,Staff[ID],Staff[Name])` |
| Classic lookup | `=VLOOKUP(A2,Table,2,FALSE)` |
| Drop-down list | Data → Data Validation → List |
| Color rules | Home → Conditional Formatting |

---

## C. Analogies and Use Cases

**Analogy:** An IF formula is like a traffic light. It checks a condition and then chooses one of two paths (green = Pass, red = Fail).

**Office use cases:**
- Attendance summary that automatically counts Present / Absent / Late
- Payroll that flags overtime or missing rates
- Staff directory that looks up a person’s department or contact number when you type their ID

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- IF, COUNTIF, and SUMIF let Excel make decisions and summarize data automatically.
- Drop-down lists reduce errors.
- Conditional formatting makes important information stand out instantly.

**FAQs**

1. **XLOOKUP or VLOOKUP – which should I learn?**  
   Learn both. XLOOKUP is better and simpler when available; VLOOKUP is still common in older files and many offices.

2. **My VLOOKUP returns #N/A.**  
   Usually the lookup value does not exist in the first column of the table, or you forgot FALSE for exact match.

3. **Can a drop-down list come from another sheet?**  
   Yes. In the Source box you can refer to a range on another sheet.

4. **Does conditional formatting slow down the file?**  
   Light use is fine. Very large ranges with complex rules can slow older computers.

---

## E. Guided Drills

**Drill – Attendance Tracker**
1. Create columns: Name, Date, Status (Present/Absent/Late).
2. Add a drop-down list for the Status column.
3. Use COUNTIF to show totals for Present, Absent, and Late.
4. Apply conditional formatting so “Absent” appears in red.
5. Save and submit as `Surname_Module7_Drill.xlsx`.

---

## F. Skill-Building Check

1. Which function chooses between two results based on a condition?  
   a) SUM  
   b) IF  
   c) AVERAGE  
   **Correct Answer:** b) IF

2. What does the last argument `FALSE` mean in VLOOKUP?  
   a) Approximate match  
   b) Exact match  
   c) Case-sensitive match  
   **Correct Answer:** b) Exact match

3. True or False: Data Validation can create a drop-down list so users pick from allowed options only.  
   **Correct Answer:** True

4. Where do you find Conditional Formatting?  
   a) Data tab  
   b) Home tab  
   c) Formulas tab  
   **Correct Answer:** b) Home tab
