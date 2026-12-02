# Module 9: Mail Merge

**Week 9 · Feb 8–13, 2027 · 1 session (S15)** · Tools: Word + Excel · Midterm Exam Feb 8–10 · Thu Feb 11 holiday

---

## A. Lesson Preview & Review

Combine Word and Excel to produce personalised letters automatically. One template + one Excel list = many letters.

**Review first:** Business letter format (Module 4) and clean Excel lists (Modules 6–7).

**By the end you can:**
- Prepare a clean Excel data source
- Start a mail merge in Word and connect the list
- Insert merge fields, an address block and a greeting line
- Preview and finish the merge

---

## B. Main Lesson

### What you need – two files
1. **Main document** (Word) – the letter with merge fields.
2. **Data source** (Excel) – one row per recipient, headings in the first row.

### Preparing the Excel data source
| Rule | Why |
|------|-----|
| Row 1 = column headings (`Title`, `FirstName`, `LastName`, `Address`, `City`, `Amount`) | These become field names |
| One recipient per row | One letter per row |
| No blank rows or merged cells | Merge may stop or skip |
| Format numbers/dates before merging (Currency, Date) | Word may show raw numbers |
| Save and **close** the Excel file | A file open elsewhere may be locked |
| Keep Excel and Word files in the **same folder** | Easier connection |
| All data on the **first sheet** of the workbook | Word reads the first sheet by default |
| Percentages, currency and postcodes formatted as the final text should look | Word shows what it reads |

### The merge steps (Mailings tab)
1. **Start Mail Merge → Letters**
2. **Select Recipients → Use an Existing List…** → pick the Excel file → choose the sheet → OK
3. Place the cursor and **Insert Merge Field** (or **Address Block**, **Greeting Line**)
4. **Preview Results** (use ◄ ► to browse)
5. **Finish & Merge → Edit Individual Documents → All → OK** (creates `Letters1`)
6. Save the merged document; or **Print Documents**

### Useful options
- **Edit Recipient List** – untick people you don't want to include; sort/filter.
- **Highlight Merge Fields** – shows where fields are.
- **Rules → If…Then…Else** for conditional text.
- Mail Merge **Step-by-Step Wizard**: Start Mail Merge → Step-by-Step Mail Merge Wizard (guides you through 6 steps).
- Other merge types: **E-mail Messages**, **Labels**, **Envelopes**, **Directory**.

### Quick Cheatsheet
| Task | Where |
|------|-------|
| Start | Mailings → Start Mail Merge → Letters |
| Data source | Select Recipients → Use an Existing List |
| Insert a field | Insert Merge Field |
| Preview | Preview Results |
| Finish | Finish & Merge → Edit Individual Documents |
| Toggle field codes | Alt+F9 |

---

## C. Analogies and Use Cases

**Analogy:** Mail merge is like a machine at the post office that prints a different name on each envelope automatically.

**Office use:** Fee notices, appointment reminders, certificates, invitations, payslip notices, labels for 200 envelopes.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- You need **two files**: a Word main document and an Excel data source.
- Clean data = clean letters.
- Always **Preview** before finishing.
- Keep both files in the same folder.

**FAQs**
1. **Does it work in Word on the web?** Limited; use Word **desktop**.
2. **My currency shows 1500 instead of ₱1,500.00.** Format the Excel column as Currency/Text before merging, or use a field switch: `{ MERGEFIELD Amount \# "#,##0.00" }`.
3. **Dates look like 44927.** Format the Excel date column as **Text** (or use a date switch).
4. **Word can't open the data source.** Close Excel, check file location, confirm the file isn't read-only.
5. **Blank lines when a field is empty.** Clean the data or use an Address Block (handles blanks).

---

## E. Step-by-Step Practice Guide

**Goal:** Merge a formal letter to at least 3 recipients. **Time:** 40 minutes.

### Part 1 – Create the data source in Excel
1. New Excel workbook → save in a folder `MailMerge` as `Surname_Recipients.xlsx`.
2. Type headings in row 1: `Title`, `FirstName`, `LastName`, `Position`, `Company`, `Address`, `City`, `Amount`.
3. Enter **4 recipients** (example row: `Mr.`, `Juan`, `Santos`, `Purchasing Manager`, `ABC Hardware`, `12 Colon St.`, `Cebu City`, `15000`).
4. Format `Amount` as **Currency**. Save and **close** Excel.

### Part 2 – Start the main document in Word
1. New Word document → save as `Surname_Activity8_Letter` in the **same folder**.
2. Add your letterhead (copy from Module 3), margins Normal.
3. Go to **Mailings → Start Mail Merge → Letters**.

### Part 3 – Connect the list
1. **Select Recipients → Use an Existing List…** → select `Surname_Recipients.xlsx` → open the sheet → OK.
2. Click **Edit Recipient List** to confirm all rows appear → OK.

### Part 4 – Build the letter with fields
1. Type the date (or **Insert → Date & Time**).
2. Click **Address Block** → OK (inserts name + address from your columns).
3. Click **Greeting Line** → choose `Dear Mr. Randall,` style → OK; or type `Dear ` and **Insert Merge Field → Title**, a space, **LastName**, then `:`.
4. Write the body (3 short paragraphs). In one sentence insert the **Amount** field, e.g., *“Your outstanding balance is «Amount».”*
5. Add a closing (`Sincerely,`), your name and position.

### Part 5 – Preview and fix
1. Click **Preview Results** → use the arrows to check each recipient.
2. Fix any formatting problems (e.g., amount format, spacing).
3. Turn on **Highlight Merge Fields** to verify placement.

### Part 6 – Finish & merge
1. **Finish & Merge → Edit Individual Documents → All → OK.**
2. A new document with one page per recipient appears – scroll to confirm 4 letters.
3. Save it as `Surname_Activity8_Merged.docx`.
4. Submit **both** files (main document and merged letters) – plus the Excel list if your teacher asks.

✔ **Check:** Each page shows a different name and address; no `«»` symbols remain.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| "Data source not found" | Keep Excel and Word in same folder; reconnect list |
| Field shows `«FirstName»` in final | Use Finish & Merge, not the main document |
| Only one letter produced | Check **Edit Recipient List** selection |
| Extra blank page | Delete the extra paragraph mark or page break at the end |

---

## F. Skill-Building Check

1. What are the two files needed for a mail merge? **A Word main document and an Excel data source.**
2. Which Word tab has the mail-merge tools? **Mailings**
3. True or False: The first row of the Excel list should contain column headings. **True**
4. Which step lets you check each letter before the final merge? **Preview Results**
5. What does Finish & Merge → Edit Individual Documents create? **One new document with a separate letter for every recipient.**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Mail merge using an Excel spreadsheet](https://support.microsoft.com/en-us/Word/mail-merge-using-an-excel-spreadsheet)
- [Use mail merge for bulk email, letters, labels, and envelopes](https://support.microsoft.com/Word/use-mail-merge-for-bulk-email-letters-labels-and-envelopes)
- [How to use Mail Merge to create form letters from an Excel worksheet (step-by-step wizard)](https://support.microsoft.com/topic/2117867a-0dc5-49cf-b9ca-fe2bded4e3fb)

**Video tutorials and guides**
- [Kevin Stratvert – Word tutorials tag page (lists “How to Mail Merge in Word (Step-by-Step Tutorial)”)](https://kevinstratvert.com/tag/microsoft-word/)
- [Kevin Stratvert – mail merge to email (YouTube, referenced in a Microsoft Q&A answer)](https://www.youtube.com/watch?v=Hk9ZZuvBPrQ)
- [UT Dallas – How to Mail Merge Using an Excel Spreadsheet in Word (university guide)](https://atlas.utdallas.edu/TDClient/30/Portal/KB/PrintArticle?ID=1000)

> **Note:** Microsoft's checklist for the spreadsheet: column names match the fields, all data is on the **first sheet**, and percentages, currencies and postal codes are formatted correctly. Word on the web cannot run a merge; use desktop Word. E-mail merges need **classic Outlook** according to the UT Dallas guide.
