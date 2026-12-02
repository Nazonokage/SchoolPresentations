# Module 9: Access Basics – Tables, Import, Queries, Forms & Reports

---

## A. Lesson Preview & Review

Excel is excellent for calculations and lists. When you need a more structured place to store and retrieve office records (employees, clients, inventory), Microsoft Access is the tool. In this short module you will learn the four main objects, import data from Excel, run simple queries, and create a form and a report.

**Important note:** Access runs only on the Windows desktop version of Microsoft 365 / Office. Plan these sessions in the computer lab.

---

## B. Main Lesson

### The Four Main Objects

| Object | Purpose |
|--------|---------|
| **Table** | Stores the raw data (like a spreadsheet but stricter) |
| **Query** | Asks questions of the data and shows filtered/sorted results |
| **Form** | User-friendly screen for entering or viewing one record at a time |
| **Report** | Formatted output for printing or exporting (PDF, Word) |

### Creating a Table

1. Open Access and create a blank database.
2. In Table Design view, define:
   - Field names (e.g., EmployeeID, FirstName, LastName, Department)
   - Data types (Short Text, Number, Date/Time, Currency, Yes/No…)
   - Primary key (usually an ID field – mark it with the key icon)
3. Save the table with a clear name (e.g., Employees).

### Importing from Excel

1. **External Data → New Data Source → From File → Excel**.
2. Browse to your Excel file.
3. Follow the wizard: choose the sheet, confirm headers, set data types, choose primary key, name the table.
4. Finish. Your Excel data is now in an Access table.

### Simple Queries

1. **Create → Query Design**.
2. Add the table.
3. Double-click the fields you want to see.
4. Set criteria if needed (e.g., Department = "Sales").
5. Run the query (red exclamation mark).
6. Save the query.

### Forms and Reports

- **Form:** Create → Form (quick) or Form Design / Form Wizard.
- **Report:** Create → Report or Report Wizard. Reports are ideal for printing or exporting to PDF/Word.

### Quick Cheatsheet – Access Essentials

| Task | Location |
|------|----------|
| New blank database | File → New → Blank database |
| Table Design view | Create → Table Design |
| Set primary key | Select field → Design → Primary Key |
| Import Excel | External Data → New Data Source → From File → Excel |
| Create query | Create → Query Design |
| Run query | Design tab → Run (red !) |
| Create form | Create → Form |
| Create report | Create → Report |
| Export report | External Data → Export → PDF or Word |

---

## C. Analogies and Use Cases

**Analogy:**  
- A Table is the filing cabinet.  
- A Query is asking the clerk “Show me only the Sales department records.”  
- A Form is the neat paper form you fill in at the front desk.  
- A Report is the printed summary the manager takes to a meeting.

**Office use cases:**
- Employee records database
- Client contact list with quick search
- Simple inventory tracking that can generate printable reports

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- Access is for structured storage and retrieval; Excel is for calculation and analysis.
- Always define a primary key.
- You can import existing Excel lists instead of retyping everything.
- Forms make data entry easier; reports make output professional.

**FAQs**

1. **Why can’t I open Access in the browser?**  
   Access is a desktop-only application. Use a lab computer or a Windows PC with Microsoft 365.

2. **Can I link an Access table back to Excel?**  
   Yes, but for this course the one-way import from Excel into Access is sufficient.

3. **What is a primary key?**  
   A field (or combination of fields) that uniquely identifies each record — usually an ID number.

4. **How do I get a report into Word or PDF?**  
   Open the report → External Data → Export → choose PDF or Word.

---

## E. Guided Drills

**Drill – Mini Employee Database**
1. Create a new Access database.
2. Build an Employees table with at least EmployeeID (primary key), FirstName, LastName, Department, HireDate.
3. Import 8–10 sample rows from an Excel file (or type them).
4. Create a query that shows only one department.
5. Create a simple form and a simple report.
6. Export the report to PDF.
7. Submit the Access file and the PDF as `Surname_Activity4`.

---

## F. Skill-Building Check

1. Which Access object stores the actual data?  
   a) Query  
   b) Table  
   c) Report  
   **Correct Answer:** b) Table

2. What should every table have to uniquely identify each record?  
   a) A form  
   b) A primary key  
   c) A chart  
   **Correct Answer:** b) A primary key

3. True or False: You can import an Excel worksheet into an Access table.  
   **Correct Answer:** True

4. Which object is best for a printable, formatted summary?  
   a) Table  
   b) Form  
   c) Report  
   **Correct Answer:** c) Report
