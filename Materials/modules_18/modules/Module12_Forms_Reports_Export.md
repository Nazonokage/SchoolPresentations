# Module 12: Forms, Reports & Export

**Week 12 · Mar 1–6, 2027 · 2 sessions (S18–S19)** · Tool: Access · **Access recap**

---

## A. Lesson Preview & Review

Make data entry easy with **forms** and present information professionally with **reports**, then export to PDF or Word. The session ends with the **Access recap**.

**By the end you can:**
- Create a form (Form tool, Form Wizard)
- Edit a form in Layout View
- Create and group a report
- Export a table or report to PDF / Word
- Review tables, import, queries, forms and reports

---

## B. Main Lesson

### S18 – Forms and Reports

#### Forms
| Method | How |
|--------|-----|
| **Form** (one click) | Select the table → Create → **Form** |
| **Form Wizard** | Create → Form Wizard → choose fields/layout |
| **Blank Form** | Add fields from the Field List |

Views: **Form View** (enter data), **Layout View** (adjust design while seeing data), **Design View** (full control).  
Navigation buttons at the bottom move between records; the **New (blank) record** button adds one.

Form tips: place fields in logical order, use clear labels, limit what users can edit, add a title and logo.

#### Reports
| Method | How |
|--------|-----|
| **Report** (one click) | Select table/query → Create → **Report** |
| **Report Wizard** | Create → Report Wizard → fields, grouping, sorting, layout |
| **Blank Report** | Build from scratch |

- **Group** by a field (e.g., Department) and **Sort** (e.g., LastName A→Z).
- Add totals in the Wizard (**Summary Options**) or in Layout View: **Design → Totals**.
- Use **Layout View** to resize columns; **Print Preview** to check the page (Landscape if wide).
- Add a title and date (Design tab).

### S19 – Export and Recap

#### Export
| To | How |
|----|-----|
| **PDF** | External Data → **PDF or XPS** → name → Publish |
| **Word** | External Data → **More → Word** (creates a `.rtf` file you can open in Word) |
| **Excel** | External Data → **Excel** |

Select the report (or table) in the Navigation Pane first.

### Access Recap Checklist
- [ ] Database, tables, fields, records, Primary Key
- [ ] Data types; Datasheet vs Design view
- [ ] Import from Excel
- [ ] Simple queries with criteria
- [ ] Form (Form tool/Wizard) and Layout View
- [ ] Report with grouping/sorting/totals
- [ ] Export to PDF/Word/Excel

### Quick Cheatsheet
| Task | Where |
|------|-------|
| Form | Create → Form |
| Form Wizard | Create → Form Wizard |
| Report | Create → Report |
| Report Wizard | Create → Report Wizard |
| Group & Sort | Report Layout → Group & Sort |
| Export PDF | External Data → PDF or XPS |
| Print preview | Home → View → Print Preview |

---

## C. Analogies and Use Cases

**Analogy:** A form is the friendly front desk; the table is the secure back-office storage.

**Office use:** Front-desk staff encode visitors/patients/students through a form; managers print monthly reports and send a PDF to the head office.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- Forms reduce errors – users see only the fields they need.
- Reports are for **printing and sharing**; they do not change the data.
- Export PDF for sharing, Word for editing.

**FAQs**
1. **Report columns don't fit the page.** Layout View → shrink columns or set Landscape orientation.
2. **Export to Word looks plain.** Access exports RTF; reformat in Word.
3. **Can I edit data in a report?** No – use the form or table.
4. **Do forms and reports update automatically?** Yes – they read from the table/query live.

---

## E. Step-by-Step Practice Guide

**Goal:** Build a data-entry form and a printable report, export the report, and complete the Access recap. **Time:** 70 minutes across S18–S19.

### Part 1 – Open your database (S18)
1. Open `Surname_Activity9.accdb` → Save a copy as `Surname_Activity10.accdb` (**File → Save As → Save Database As**).
2. In the Navigation Pane select the `Employees` table.

### Part 2 – Create a form
1. **Create → Form** → Access builds a form.
2. Switch to **Layout View**: change the title to `Employee Entry Form`; drag fields to reorder.
3. Add a logo: **Form Design → Logo** (optional).
4. Switch to **Form View**; click **New (blank) record** (▶*) at the bottom and add 2 new employees.
5. Save the form as `frm_Employees`.

✔ **Check:** The new records appear in the Employees table.

### Part 3 – Form Wizard variation
1. **Create → Form Wizard** → table `Employees` → choose `FirstName`, `LastName`, `Department`, `Position` → Columnar → Finish.
2. Compare it with the one-click form.

### Part 4 – Create a report
1. Select `Employees` → **Create → Report Wizard**.
2. Choose fields: `Department`, `LastName`, `FirstName`, `Position`, `DailyRate`.
3. **Group by Department** → sort by `LastName` ascending.
4. Summary Options → **Avg** and **Sum** of DailyRate.
5. Layout: Stepped, Landscape; Title: `Employees by Department` → Finish.

### Part 5 – Adjust the report
1. **Layout View** → resize columns, widen the DailyRate column.
2. **Design → Title** to adjust; add **Page Numbers**.
3. **Print Preview** → check one-page width → Close Print Preview.

### Part 6 – Export (S19)
1. Select the report → **External Data → PDF or XPS** → save as `Surname_Activity10_Report.pdf` → Publish.
2. **External Data → More → Word** → save the RTF; open it in Word and format the title.

### Part 7 – Access recap & short practical (S19)
1. Tick the Access Recap Checklist above.
2. Practical: in a new database, create a `Visitors` table (VisitorID AutoNumber, Name, Purpose, DateIn), create a form, enter 3 records, and make a one-click report.

### Part 8 – Submit
Submit `Surname_Activity10.accdb` and the PDF.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| Form fields misaligned | Select them → Arrange → Align |
| Report has blank pages | Reduce width: right margin must fit page width |
| PDF option missing | Install the PDF/XPS add-in or print to PDF |
| Can't edit the form design | Switch to Layout/Design View |

---

## F. Skill-Building Check

1. Which object is best for daily data entry? **Form**
2. Which object prints a summary of data? **Report**
3. Which tab has Export options? **External Data**
4. True or False: A report can group records by a field such as Department. **True**
5. Which view lets you adjust a form while seeing live data? **Layout View**
6. In what file type does Access export to Word? **RTF (opens in Word)**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Top 10 reasons to use Access with Excel (import, forms, reports, PDF)](https://support.microsoft.com/en-us/Excel/top-10-reasons-to-use-access-with-excel)
- [Export data to Excel (Access)](https://support.microsoft.com/en-US/Access/export-data-to-excel)

**Video tutorials and guides**
- [Kevin Stratvert – How to use Microsoft Access (Beginner Tutorial: tables, form, SQL, report)](https://kevinstratvert.com/2021/06/24/how-to-use-microsoft-access-beginner-tutorial/)
- [Kevin Stratvert – Access playlist (link from his video description)](https://youtube.com/playlist?list=PLlKpQrBME6xJ4Mxv00syl8iOSgL-GVLMG)

> **Note:** No separate Microsoft Support page for the Form Wizard / Report Wizard was retrieved; the *Top 10 reasons* page describes both and PDF export. Kevin's Access tutorial demonstrates a form and a report.
