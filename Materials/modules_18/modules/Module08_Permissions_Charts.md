# Module 8: Permissions, Charts & Excel Recap

**Week 8 · Feb 1–6, 2027 · 2 sessions (S13–S14)** · Tools: Excel + Word · **Excel recap** · Assignment 2 due in S14 (before Midterm Exam Feb 8–10)

---

## A. Lesson Preview & Review

You can calculate, sort, filter and validate data. Now you **protect** your work and **present** data visually, then bring an Excel table or chart into a Word report.

**By the end you can:**
- Lock/unlock cells, protect a sheet and a workbook
- Set Allow Edit Ranges
- Create and format a chart
- Place an Excel table or chart into Word
- Review all Excel skills (recap)

---

## B. Main Lesson

### S13 – Permissions and Charts

#### Why protect?
Protection prevents accidental changes to formulas, totals and headers while still letting users type in the cells meant for input.

#### How protection works
- By default **every cell is Locked**, but locking only takes effect **after the sheet is protected**.
- So the order is: **(1) unlock the input cells → (2) protect the sheet.**

#### Lock or unlock cells
1. Select the cells users may edit.
2. **Ctrl+1** (Format Cells) → **Protection** tab → **untick Locked** → OK.

#### Protect Sheet
1. **Review → Protect Sheet**.
2. (Optional) type a **password** – write it down; Excel cannot recover a forgotten password easily.
3. Choose what users may still do (Select unlocked cells, Format cells, Sort, Use AutoFilter…).
4. OK. To remove: **Review → Unprotect Sheet**.

#### Protect Workbook (structure)
**Review → Protect Workbook** stops users from adding, deleting, renaming or moving sheets.

#### Allow Edit Ranges
Lets specific ranges be edited (optionally with their own password) while the rest stays locked.
1. **Review → Allow Edit Ranges → New…**
2. Give a title (`Attendance Input`), select the range → OK.
3. **Then** click **Protect Sheet** (this dialog's button or Review → Protect Sheet).
> Allow Edit Ranges is greyed out if the sheet is already protected – unprotect first.
> Giving *named users* permission needs a Windows domain. At school (no domain) use a **password for the range** in the same dialog.

#### Sharing
**Share** (top right) → add people or copy link → set **Can edit / Can view**. Protection stays active for people who open the shared file.

#### Charts
| Chart | Best for |
|-------|----------|
| **Column / Bar** | Comparing categories (sales per month) |
| **Line** | Trends over time |
| **Pie** | Parts of a whole (use ≤ 5 slices) |

**Create:** select data **including headings** → **Insert → Recommended Charts** (or pick a type) → OK.  
**Format:** click chart → **Chart Design** (styles, colors, **Quick Layout**) and **+ Chart Elements** (title, axis titles, data labels, legend). Right-click → **Format** for details.  
**Good chart habits:** clear title, labelled axes, no clutter, readable colors.

### S14 – Excel → Word, Recap

#### Putting Excel data in Word
Copy from Excel, then in Word use **Home → Paste ▾ → Paste Special**:
| Option | Result |
|--------|--------|
| **Keep Source Formatting** | Editable Word table that looks like Excel |
| **Use Destination Styles** | Word table with the Word theme |
| **Link & Keep Source Formatting** | Updates when the Excel file changes |
| **Picture** | Static image |
For a **chart**: copy the chart → paste in Word → use the **Paste Options** icon (Embed Workbook / Link Data / Picture).

### Excel Recap Checklist
- [ ] Workbook/worksheet, Name Box, Formula Bar
- [ ] AutoFill, SUM/AVERAGE/COUNT/MIN/MAX/IF, `$` references
- [ ] Sort, filter, Table (Ctrl+T)
- [ ] COUNTIF, SUMIF, XLOOKUP/VLOOKUP
- [ ] Data Validation and Conditional Formatting
- [ ] Unlock → Protect Sheet, Allow Edit Ranges, Protect Workbook
- [ ] Create and format a chart; paste into Word

### Quick Cheatsheet
| Task | Where |
|------|-------|
| Unlock cells | Ctrl+1 → Protection → untick Locked |
| Protect sheet | Review → Protect Sheet |
| Protect workbook | Review → Protect Workbook |
| Allow edit ranges | Review → Allow Edit Ranges |
| Insert chart | Insert → Recommended Charts |
| Paste options in Word | Home → Paste → Paste Special |

---

## C. Analogies and Use Cases

**Analogy:** Protecting a sheet is like locking a filing cabinet but still allowing certain people to open specific drawers.

**Office use:** Payroll sheets where only the "Days Worked" column can be edited; sales charts inserted in monthly reports.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- **Unlock** the cells users should edit **before** protecting the sheet.
- Use a password only if you can store it safely.
- A chart needs clear titles and labels.
- Choose Paste Special wisely: embed, link, or picture.

**FAQs**
1. **I protected the sheet and now nobody can type anywhere.** You forgot to unlock the input cells. Unprotect → unlock → protect again.
2. **I forgot the password.** There is no easy recovery. Keep a copy of the unprotected file in a safe place.
3. **My Word chart did not update.** It was pasted as picture/embedded. Use **Link Data**, or edit the embedded copy.
4. **Which chart for percentages?** Pie (few slices) or stacked bar.

---

## E. Step-by-Step Practice Guide

**Goal:** Create a protected payroll sheet with a chart and embed it in a short Word report (basis for **Assignment 2**). **Time:** 60–75 minutes across S13–S14.

### Part 1 – Prepare the payroll sheet (S13)
1. Open your `Surname_Activity5` payroll workbook → **Save As** `Surname_Activity7`.
2. Make sure it has: Name, Position, Days Worked, Daily Rate, Total Pay (`=C2*D2`), Bonus, and a total row.
3. Add a title in row 1 if you like (insert a row at the top).

### Part 2 – Unlock only the input cells
1. Select **Days Worked** and **Daily Rate** cells (C and D, data rows only).
2. Press **Ctrl+1 → Protection** → **untick Locked** → OK.

### Part 3 – Allow Edit Ranges (optional extra)
1. **Review → Allow Edit Ranges → New…** → Title: `Days Input` → Range: C2:C7 → OK.
2. Leave the dialog open and click **Protect Sheet…** (next step).

### Part 4 – Protect the sheet
1. In the Protect Sheet window, type a password (`1234` for practice) → keep "Select locked cells" and "Select unlocked cells" ticked → OK; retype password.
2. Try to type in the **Total Pay** column → Excel blocks you ✔.
3. Change a value in **Days Worked** → Total Pay updates ✔.

### Part 5 – Protect workbook structure
1. **Review → Protect Workbook** → OK (no password for practice).
2. Right-click a sheet tab → note that Delete/Rename are disabled ✔.
3. Unprotect both (**Review → Unprotect Sheet / Protect Workbook**) when you want to edit again.

### Part 6 – Create a chart (S13)
1. Select **Name** and **Total Pay** columns (hold Ctrl to select two columns).
2. **Insert → Recommended Charts** → **Clustered Column** → OK.
3. Click **Chart Title** → type `Total Pay per Employee`.
4. **+ Chart Elements →** tick Data Labels; add **Axis Titles** (Employee / Pesos).
5. **Chart Design → Change Colors** and choose a style.

### Part 7 – Excel table/chart into Word (S14)
1. In Excel: select the payroll range → **Ctrl+C**.
2. Open Word → new document → heading (Heading 1) `Payroll Summary`.
3. **Home → Paste ▾ → Paste Special** → choose **Keep Source Formatting** → table appears.
4. Back in Excel: click the chart border → **Ctrl+C** → in Word, paste and choose **Link Data** (or Picture).
5. Add a short paragraph that explains the highest and lowest pay; add a caption: right-click chart → **Insert Caption**.
6. Save Word as `Surname_Activity7_Report.docx`.

✔ **Check:** The Word report shows the table and chart with a title and a short explanation.

### Part 8 – S14 Recap + Assignment 2
1. Go through the Excel Recap Checklist above.
2. Read **Assignment 2** in Teams; plan; build; check against the rubric.
3. Turn in `Surname_Assignment2` before the Midterm window.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| Allow Edit Ranges greyed out | Unprotect sheet first |
| Cannot select chart data | Hold Ctrl to select non-adjacent columns |
| Chart missing in Word after moving file | Linked file moved – use Embed or Picture |
| Locked-out of editing | Unprotect with password; keep copies |

---

## F. Skill-Building Check

1. What must you do before protecting a sheet if you want users to edit some cells? **Unlock those cells first.**
2. Where is Protect Sheet? **Review tab**
3. Which chart type shows parts of a whole? **Pie**
4. True or False: Cells are locked by default, but locking works only after the sheet is protected. **True**
5. Which paste option updates when Excel changes? **Link (Link & Keep Source Formatting / Link Data)**
6. What does Protect Workbook (structure) prevent? **Adding, deleting, renaming or moving sheets.**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Protect a worksheet](https://support.microsoft.com/en-us/excel/protect-a-worksheet)
- [Lock cells to protect them in Excel](https://support.microsoft.com/en-US/Excel/lock-cells-to-protect-them-in-excel)
- [Lock or unlock specific areas of a protected worksheet (Allow Edit Ranges)](https://support.microsoft.com/excel/get-started/lock-or-unlock-specific-areas-of-a-protected-worksheet)
- [Copy from Excel to another Office program (paste options, link chart/data)](https://support.microsoft.com/en-au/word/copy-from-excel-to-another-office-program)

**Video tutorials and guides**
- [Kevin Stratvert – Excel Formulas & Functions (general Excel practice)](https://kevinstratvert.com/2025/06/09/excel-tutoring-for-beginners-learn-formulas-functions-step-by-step/)

> **Note:** Microsoft Support says giving *specific users* permission to edit ranges needs a Windows **domain**. Without a domain, use a **password for the range** instead. Also: if you forget a sheet password, Microsoft cannot retrieve it. No Kevin Stratvert video on sheet protection was found.
