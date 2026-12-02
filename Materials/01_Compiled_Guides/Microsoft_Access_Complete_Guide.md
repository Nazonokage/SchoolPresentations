# Microsoft Access: Complete Course and Reference Guide

**Integrated Software Applications (BSOA) · Second Semester AY 2026–2027**  
**Compiled:** 26 November 2026  
**Purpose:** detailed teaching, study, and reference guide assembled from the course planning files, weekly module drafts, supplied video transcripts, and available research notes.

> This is a consolidated study document. App menus and feature availability can vary by Microsoft 365 version, device, and school account. Use the teacher’s current instructions for class submissions and verify security-sensitive settings in the actual environment.

## 1. Purpose and role in the integrated course

Access is the course tool for managing related office records as a database. It complements Excel when records need consistent structure, relationships, repeatable forms, queries, and reports. The course sequence imports a small Excel dataset, builds a table, asks questions with queries, and presents results through forms and reports.

## 2. Core concepts and practical guidance

- Plan the purpose and entities before building: employees, departments, clients, inventory items, and transactions are different record types.
- A table stores one kind of entity. Define fields with clear names and suitable data types; choose a primary key that uniquely identifies each record. Do not use a changeable name as a key when a stable ID is possible.
- Reduce duplicate facts by separating related entities into tables and connecting them with keys. Define relationships carefully and use referential integrity when it fits the data.
- Import from Excel only after cleaning headers, types, blanks, and duplicates. Review the import preview, identify or add a primary key, and check row counts and sample values afterward.
- Queries retrieve or calculate selected records. Specify fields, criteria, sorting, and joins deliberately; test criteria against known records and avoid updating/deleting data until the selection is verified.
- Forms provide a safer, clearer way to enter and review records. Use labels, controls, navigation, and validation to reduce entry errors.
- Reports organize query/table results for reading and printing. Set grouping, sorting, totals, page layout, titles, and readable columns; preview before export.
- Export to Excel for analysis, or to Word/PDF for distribution. Validate that exported rows, columns, formatting, and totals are correct. Access availability may depend on the computer and license; confirm lab installation.

## 3. End-to-end integration workflow

Excel source list → clean and import into Access → confirm table fields and key → query records → present data with a form/report → export selected results to Excel or Word/PDF → validate output → submit through Teams.

## 4. Course placement and assessment context

The course outline schedules this tool as part of an 18-week sequence, with weekly activities submitted through Microsoft Teams. Recaps, assignments, and the “Office in a Folder” project connect individual skills to office administration tasks. The complete module drafts below retain their planned sequence, activities, and checks.

## 5.1 Weekly module source: Module09_Access_Basics.md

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

## 7. Integrated office workflow and quality checks

| Stage | Tool | Output/check |
|---|---|---|
| Class instructions and hand-in | Teams | Read rubric, use correct filename, confirm Turned in status |
| Draft and formal communication | Word | Consistent styles, accurate content, reviewed spelling, suitable page layout |
| Calculations and analysis | Excel | Clean table, verified formulas, validated inputs, readable chart, intentional protection |
| Structured records | Access | Appropriate fields/key, checked import, tested query, readable form/report |
| Communicate results | PowerPoint | Clear story, consistent master, verified charts/media, rehearsed delivery |
| Final delivery | Teams | Submit requested editable files and exports; verify each attachment and status |

Before submission, confirm the file opens, the correct version is attached, names and dates are accurate, linked content works or has been made portable, and any sensitive information is shared only with intended recipients.

## 8. Full supplied transcript source material

The transcript text below is retained in full to preserve examples, demonstrations, terminology, and details that may not all appear in the concise guidance above. Repeated explanations across videos are intentionally kept because they represent separate source material.

### 8.1 Transcript of How to use Microsoft Access - Beginner Tutorial.md

Hey everyone, Kevin here. Today I want to  show you how you can use Microsoft Access.
So many of you have requested this  video in the comments, so here it is.
Also, I wanted to do this video as well because I kind of have a soft spot in  my heart for Microsoft Access.
When I first met my wife, we were both  working at Microsoft at the time, and she was on the Microsoft Access team, so  I really felt like I had to do this video.
Now you might be wondering,  what is Microsoft Access?
It's a relational database program,  and as we jump into this video, we'll find out more about what that even means.
But at a very high level, you can use  Microsoft Access to track customers, to track orders, to track assets,  and the list goes on and on of the types of things that you can  use or track with a database.
Now one of the first questions you might have  is why would I use something like Access?
I could just enter information  into an Excel spreadsheet.
Why would I ever need to use a database?
I'm in Microsoft Excel here and sure  I can track information here as well.
Let's say I want to track orders  for the Kevin Cookie Company.
I have customer information over here  on the left and then I have the order information over on the right-hand  side. So this works too, right?
Well, actually, it's not really that  efficient at tracking this information.
Let's say that maybe Bill comes in and he really  loves our cookies, so he placed another order.
So, I want to enter another  row with his new order.
So here I'll take all of his customer information, I'll paste it down here, and then I'll  enter in the additional order details.

Now this is what's referred to as a flat file.
There are no relationships between  this data, and it's really inefficient.
So here you'll see now that  I've had to copy Bill’s data from up here and I've had to paste it in again.
So right now, I'm carrying his data twice.
With a database you don't have to do this.
We could set up different tables for the  customer information and a different table for the order information. Also, with  an Excel spreadsheet, you're limited to just over 1,000,000 rows of data, and so  if you have more data than that, well, unfortunately Excel won't be able to handle that.
Also, if I go back to all the order information  here, if I want to extract interesting insights from this data, maybe I want to write a query,  and I can do a little bit of that with Excel.
I could filter the different columns, I could  insert a pivot table, I can try to manipulate the data to get an interesting view, but  sometimes you just need to be able to write a query and then to pull together a report, and  unfortunately, that's not that easy with Excel.
So that's where databases win out.
All in all, Access is a fantastic  tool for individuals or for small businesses that need to track things.
However, if you're let's say a mid-sized company,  or even a large company, you'll probably start to realize some of the limitations of Microsoft  Access, and to be totally fair, when I worked at Microsoft, I was on some teams that used Access  just as a really quick and simple database.
If you're a larger company, you'll probably  look at other options like Oracle, MySQL, Microsoft SQL Server, Mongo DB, and the list goes  on and on of solutions that are more scalable.
However, what I will say is Microsoft Access is  a fantastic tool to learn the fundamentals of database design. To learn the fundamentals  of database design, in this tutorial, we're going to build our own database  today, and you're welcome to follow along.
You know, I've been meaning for a long  time to create a database for the Kevin Cookie Company to track our orders and  this seems like the perfect opportunity.
Yes, I did figure out a way once again to  incorporate the Kevin Cookie Company into a video. We'll start off by creating  tables, then we'll go ahead and create an order entry form. This way other people  can come in and add data to our database.
Then we'll write a query so we can extract  interesting insights from our data, and then at the very end, we'll create a report so  we can share some of those insights with others.
With all that said, by the end  of this video, you should have pretty good working knowledge  of how Microsoft Access works.
All right, well enough talk, why don't we jump  on the PC and let's start building our very first database. To get started with Microsoft  Access, go ahead and launch the application, and that'll drop you on the start page, or right  here, what’s also referred to as the home view.
Right here at the top you  can create a new database.
We can start off with a blank database,  and in a moment, we'll do that.
Over on the right-hand side, you also  see a whole bunch of different templates.
If there's a template that  matches what you're trying to do, this could help you save a little bit of  time and you can go in and just tweak it.

There's also a massive collection of templates  that you can look at by clicking right here.
Down below you can search for different  databases you might have worked on in the past and here you can see all of your recent databases.
One of my favorite features, when you hover  over right here, you'll see a pin icon.
When you click on this, this  will add it to the pinned view.
So, this is just a quick way to get back to the  files or the databases that you use most often.
OK, to get started, let's go back up to  blank database and let's click on this.
This opens up a dialog where we can type in  a filename for this database and I'm going to call this cookie orders, and if you want to  follow along, feel free to give it the same name.
I'll leave it in the default location right here  in documents, and next, let's click on create.
This now drops us into a new Access  database, and congratulations, you've now created your first database.
There's not much here yet, but don't worry,  we're going to go through step-by-step how to build this out, and before we  jump in, I do want to orient you to the experience and just talk about some  very, very basic database terminology.
Over on the left-hand side, we can see that Access  created Table1 and we're going to start building out Table1 first, and like I said, I want to track  customers and orders for the Kevin Cookie Company.
So, we'll use Table1 to track  the customer information.
So, we're going to keep that  separate from the order information.
Also, over here on the right, if you've  ever used Microsoft Excel before, this probably looks familiar.
We have all of these different cells.
The terminology here is a little bit different.
In Excel, we refer to these as  columns, and we refer to these as rows.
In Access, it's a little bit different.
We refer to a column as a field, and  then a row is referred to as a record.
So, we're going to be adding  records to our database.
Let's get started now by adding  some fields to this table.
Now up here, the first field is referred to as ID, and once again, I want to use this table  to track all of our customer information.
ID on its own isn't that descriptive.
I want to update it to be Customer ID.
To update the name, you can simply double click on the field and then here I  can type in my own value.
I'll type in customer ID, and that looks good  now. Once I'm done typing that in, hit the tab key and that'll bring you over to the next field, and  here, first off, you need to choose the data type.
The data type defines what type  of data you're going to insert in.
For this, I wanted to track customer information.
So, this is going to be things like the  customer’s name, the first name, the last name, the e-mail address, the phone number,  and all of those pieces of information, or all of those fields will simply  be the short text data type.
However, later on when we get to the order sheet,  we're going to add numbers, and so we'll select a different data type. As you're entering data,  feel free to look through all the data types to see if one of these best matches the data  that you want to enter. For the first field, I want this to be the first name, so I’ll  select short text. Now it's called short text, but it allows up to 255 characters,  which is actually a pretty good length, so it'll capture all of the different fields  that we want to insert into this table.
If you want long text, that allows it to go much, much longer, but once again, short text  should be sufficient. I’ll select this.
Once I select that data type, now I  can type in the name for the field.
I'm going to call this first name.
Once I finish typing that in, I'll hit tab and  here I can select the data type for my next column and for this one, this is going to be  the last name, and I'll go through and add all of the different fields  for the customer tracking table.
I've now added all of the different fields  to this table, and if you're following along, feel free to pause this video and you can  then enter in all of these different fields.
The data type for all of these is short text.
At the very end, I want to add one additional  field, and this one is going to be notes.
So, let's say maybe a salesperson for  the Kevin Cookie Company comes in, they add a customer and maybe you want to  include things like the customer’s kid’s names.
There's nothing like remembering the  customer kid’s names to close a deal.
Or maybe you want to include other  information like the customer’s birthday.
All that type of stuff.
And this might be a little bit longer than  short text, so here I'll click over here, and instead of going with short text, I'll go with  long text, and for this field, I'll call it notes.

This should now include all  of the different fields that we want to include as part of this customer table.
Now that we've entered in  all of the different fields, I want to show you how you can  go back and make edits to these.
So, let's say you enter something in, but maybe you screwed something  up or you want to change the text.
Right here, I can click on one of these field  headers and you can very quickly update the text.
Also, when I click on one of these field headers  right up here, that opens up the fields ribbon, and right here I can always go  back and modify the data type.
So just because you choose a data type  doesn't mean you're locked in on it.
Right down below, I can also adjust the width  of these different fields, and here if I right click on one of these field headers, it opens up  a context menu where I can do all sorts of things.
For example, I can hide fields,  I could also unhide fields.
Here you can freeze fields if you've  ever done that in Excel before.
It's the same exact concept and right  down here I could insert a field.
Let's say I want to insert something between  e-mail address and phone, I can do that.
I could also rename here  again, and I can delete fields.
So, all types of different actions I can take to make sure that the table has the  structure that I want it to have.
Now that we've gone through and we've created  all of our different fields, I want to show you a quick way where you can look at your fields  and also modify the different data types.
Down here, in the bottom right-hand corner,  you can enter what's called the design view, and when I click on that,  first I have to name my table.
Right now, it's Table1, but I  want it to be more descriptive.
Once again, this is tracking customer  information, so I'll call this table customers.
Once you finish typing in the name, click on OK.
This now drops me into the design view and here  again I can see all the different field names.
You can also add field names here.
This is a pretty quick way  to add additional fields.
Also over on the right-hand side, here you can  quickly verify what the data type is for each one of your fields, and here too you can click on  it, and you can change the data type very easily.
Over on the right-hand side, let's say maybe  your field names not really that descriptive, you can also add a description  with some additional details.
Let's jump back into the datasheet view. To  do that, right down in the bottom right-hand corner again, we can toggle back and  forth between these different views.
I'll click into the datasheet view.
This drops us back into the datasheet view,  and we're ready to start adding some records.
Right now, we have all the fields in place, and I want to add the first customer  and the first customer is me.
I'm probably one of the best customers.
Any time you finish a batch of  cookies, I end up eating a lot of them.
So right here, I'll go in and fill out my details.
Feel free to do the same for yourself. Here  I'll type in my first name, I'll go over and I'll type in my last name. One thing to call  out, as I start typing in information here, you'll see that it automatically assigned an ID.
So, every time you go through,  and you add a new record, it'll automatically get an ID assigned to it.
As a quick note on this ID, this is also  what's referred to as the primary key.
And what is a primary key?
Well, this is a unique identifier.
So basically, every single customer  record that we add to this table will have its own unique identifier.
So, no other customer will have the same ID as  me, and of course, I'm the number one customer.
I probably eat the most cookies, so it's  really fitting that I have the number one.
We're also going to use this primary  key to connect to other tables later on, and don't worry if that sounds complicated, I'll  show you exactly how we go about doing that.
In the meantime, let's go through and fill  out the details of the first customer.
Once you enter in the first customer,  hit the enter key and that'll bring you down to the next record and now you can go  through and add some additional customers.
Now just for purposes of this demonstration,  I want to go through, maybe add about four or five different customers just  so we have some examples in the data.
Feel free to do the same and make  up some customer information.
I've now entered in a whole bunch  of sample customer information.
If you don't want to type in customer information  but you still want to follow along, I've included the link to this database and the description.  This will allow you to access this database.
We've now finished all the customer  information and I now want to add one more table with all of the order information.
To add another table, let's go back up to  the top ribbon and let's click on create.
Right over here we can create a new table.
I'll click on the one that says table.
This drops us into a new table, and just like  before, we need to build this out. Right up here, the first field is called ID and I  want this to be more descriptive.
I'll double click on this just like we did  before and this time I'll call it Order ID.
For the next field, I want to tie  this back to the customers table.
Once again, this is one of  the big benefits of databases.
You can relate information, so you could  connect one table to another table.
So here I'll click on tab and for this  field I want it to be a number data type.
I'll click on number and now  I can type in a field name.
For this one, I'm going to type in Customer ID.
We're going to connect based on that  primary key from the previous table.
I want to add a few more fields.
For this one, I want to include the order  date and a date is the date and time.
I'll select that as the data type  and here I'll type in order date.
I'll add another field for cookies ordered  and this is going to be a number data type.
Here I'll call it cookies ordered.
I'll add another field for the  revenue. Here I'll click over here, and this is going to be a currency type.
Next, I'll type in revenue.
I'll add one more field called order filled.
This is basically so our warehouse staff  can go in and indicate whether the order has been fulfilled or if it's unfulfilled and  they still have to package it and ship it.
Here, I'll click on this field and right  down here there's the option for yes, no.
So, if they say yes, it's already been shipped.
If not, it hasn't, and I'll  call this field order filled.
Lastly, I want to add one more field, however  this one is going to be a little bit different.
This is going to contain the revenue per cookie, and we have all of the information stored  within here to be able to calculate that.
Here, I'll have the revenue and I'll  also have the number of cookies ordered.
So right here let's click on this  dropdown where we can select the data type and this is going to be a calculated field.
We'll see in a moment what this does. Right  down here, let's go down to calculated field and revenue per cookie, that's going to be a  number, so let's select the number data type.
This opens up an expression builder in Access, and  you can build all types of different expressions.
One way to think of it is it's kind of  like entering in a formula. Now once again, I want to calculate the revenue per cookie.
So down here I see some of the expression  categories, I'll take the revenue, and when I double click on that, you see it inserts revenue  here and I want to divide by the cookies ordered.
So, I'll answer the divide sign, and then  right down here, I'll click on cookies ordered.
So, I'm going to take the revenue divided  by the cookies ordered and that looks good.
Next, let's click on OK. This drops me back into the table view and now I can  type in a name for the field.
For this one, I'll type in revenue per cookie.
I can now fill in some order details.
So over here for the first customer, this  will be Kevin who orders some cookies.
Now if you remember back on the customers  table, customer ID one is for Kevin.
So right back here in my order table, I'll  type in customer ID number one. Right here, I'll enter in the order date. I entered in an  order date and here I can type in cookies ordered.
Now if you know Kevin as a customer, he really  loves cookies, so we're going to put down an order for 50 cookies, and these  were some pretty premium cookies.
They're about $2.00 per cookies,  so I’ll enter revenue of $100.
Now that I have that entered in, one thing  you'll see is it automatically calculates the revenue per cookie. Right over here, the  order hasn't been filled yet, so I'll leave that checkbox unchecked. Now that we've finished  filling out the basic structure of this table.
Once again, if we want to rename it, we can go down here and click into the design  view and then we'll be able to rename this.
Alternatively, I can also close this table  and it'll ask me if I want to save it.
I'll click on yes, and here  I can now give it a name.
I'll call this table orders.
I've now finished saving my orders table and over on the left-hand side you'll  see that I have two tables now.
I can go up here and I can close the customers  table and now all of my tables are gone.
But don't worry, we can easily get them back. Over  on the left-and side, I can click on customers, and I can click on orders and that  brings those tables back into view.
I now want to go through and add  some additional sample orders.
So, I'll go through and maybe type  in five or six different orders.
I've now gone through, and I filled  out a whole bunch of sample data.
Now one of the great things  about creating a database, here you'll see with the customer ID I don't  have to repeat the customer information.
I simply have to reference that ID and then for this order I can fetch  all of the customer information.
However, first off, I have to connect this  customer ID to the customer table over here.
How do we do that?
So, up at the top, let's go up  to database tools on the ribbon.
Once we click on that, there's  an option for relationships.
Let's click on this.
Within relationships, I can define how  different tables relate to one another and over on the right-hand  side, I see all of my tables.
I have two tables.
I'll click on customers, and  I'll pull that into this view.
Next, let's go over to orders, click  on that, and pull that over as well.
So here now I see my two tables and you can see  all of the fields in those two different tables.
Right up here you can see a key icon and that  indicates what the primary key is in that table.
Now here I have the customer  ID in my orders table, and I also have the customer  ID in my customers table.
Now I can simply click on the customer  ID, and I'll drag that over to the customer ID over in the orders table.
That opens up a prompt where  I can edit the relationship.
So here I'm saying that this value  or this field in the customer table is the same as this field in the orders table.
So right now I'm saying that these  two values or fields are the same.
Next, I'll click on create and you'll see now  that there's a connection between these two.
So, this is how Access knows how these  two tables relate to one another.
Once we're all done with this, let's  go to the top and click on close.
This opens up a prompt to save the relationships.
I'll click on yes. Along with manually entering  in data into your database, you can also import it from other sources. Right up here on the  ribbon, there's the option for external data.
When we click on this, over on the left-hand side, you can see all the different places  that you can bring data in from.
For example, you can bring it in from a file,  from a database, from different online services.
So, there are lots of different ways that  you can get data into Microsoft Access.
So far, we've been entering data  directly into the table view.
But let's say you want to have other people  in your organization come in and add data.
This might not be the most user-friendly view.
Instead, you might want to create  a form that makes that easier.
Over on the left-hand side,  I'll select the customer table.
Right up here, let's click  on create on the ribbon, and right here in the middle,  there's a section for forms.
This will help us create a form  for data entry and you could also use it to review the different  records that are in your tables.
There's a form wizard that'll  help you through the process.
You could also start from blank.
There's a form designer, or  you could simply create a form.
This is going to be the easiest way  to create a pretty effective form, so I'll click on form right here.
This now drops me into a new form and down below  I can see a sample of what the form looks like.
So, this will be a lot easier for others  to come into and start adding information, and they can also use it to review information.
Now, because we connected the customer table  to the orders table, you'll see here all of the customer information shows up and down below  it has all of the related order information.
So here, if I jump through the different  records, here I can go to the next record.
Here I see Sheryl as my second customer, and  she has two orders associated with her. Right up on top, I can design what my form looks  like, so I can choose different themes.
I can choose different colors.
I can add different controls to my form.
I can even add a logo if I wanted to personalize  it with the Kevin Cookie Company logo.
Down in the bottom right-hand corner, just  like we could do in the table view, here I can launch the design view, and within the design  view, I can modify what this form looks like.
Right up here there's a form header.
There are also details, and here I see a footer.
I can take these different elements  and I can move them around.
I could design the form how I want it to look.
Over on the left-hand side right down  here, I could also launch the form view.
If you're going to have people in your  organization going through and filling out forms, this will be likely the view that they see.  Here they'll see all the customer information, but they won't be able to modify the form.
To add a new customer record, you simply go down to the bottom and you can click on  this icon to add a new blank record.
When you click on that, you can then go through  and you can fill out the form and right down here someone could go in and add some additional  order IDs. So, this makes it really easy to get new data into your database without having to see  the tables and all of the details of the database.
Once you're all done customizing your  form, we can close out this form.
Right up here, let's click on the X  icon and I want to save this form.
So, I'll click on yes and  then you can give it a name.
I'll call this order form.
Once you're done typing in the name, click  on OK. Over on the left-hand side now, you'll see that it added a new category.
So, we have our tables and now we have a new form.
I can double click on order form, and  this will open up that form again.
In the introduction, I mentioned that much of the  power of databases comes from being able to run queries, and in a moment, I'll show you how  you can run and also write your very own query.
To create a query, let's go up to  the top ribbon and click on create.
Within create, right here near the middle,  there are two different options for queries.
You can use the query wizard, and there's  also something called query design.
We're going to use query design.
You'd be amazed at how many advanced  queries I've written using query design.
Let's click into this.
This opens up the query  designer and I want to write a pretty basic query that shows me all  the orders that haven't been filled yet.
I need to provide this to the warehouse  crew so they can send out the orders.
Now, right here in the designer,  right now we just have a blank slate.
How do we start building out a query?
And once again, this is just a drag and drop  way of building queries, so it's extremely easy.
In a moment, I'll show you what the SQL looks like  to actually run the query, but we're just going to start out with this GUI or this graphical user  interface first. Over on the right-hand side, you see this pane that's called add tables and we want  to query against the data that's in these tables.
So, I'll take customers first and I'll drag it  out into the view. Here I'll expand the rectangle just so we can see all of the details.  Right next to it, I also have orders.
Let's click on that and  let's pull that in as well.
Here I'll also adjust the size of this rectangle.
In an earlier step we went through, and we defined a relationship between  this customer ID and this customer ID.
So, these two tables are connected.
So, I could do things like for a  specific customer show me all of the orders because these two tables are related.
Now, once again, I want to show  all orders that haven't yet been filled, and for this I'm going  to send it to the warehouse crew.
And so, they're going to need stuff  like, well, what is the customer’s name, and what is their address where  they should send the order.
So over here I want to pull in  some information for this query.
I want to show the first name, so  I'll double click on first name.
Here you see that first name shows up down below.
I also want the last name.
I want the customers address, the city, the  state, and also the zip and the country.
They're going to need all of this  information to send cookies to this customer.
Now over on the right-hand side,  I have some additional information and the warehouse crew is going to have  to know, well what was the order date.
They also need to know how  many cookies were ordered, but they don't need to know stuff  like the customer ID or the order ID.
That's not really essential for what  they're doing so I won't select these.
Right down here there's also the  option that says order filled.
Let's click on that one.
This is all going to run a query and it'll  give me back all of this information.
But once again, I only want to show the  orders that haven't yet been filled.
You'll see down here, it shows the field, it shows  the table it's coming from, here I can sort it.
I could also decide whether I want to  show it or if I don't want to show it and right down here, I can define criteria.
So, this is kind of like or  basically it's a filter for one of these fields. Over on the far  right hand side, I see order filled, and for this one I'm going to enter  an equal sign and then type in no.
So, this means that the  order hasn't been filled yet.
So right now, I have my query in place.
Down in the bottom right-hand corner,  I can click on the datasheet view.
Let's click on this to see what the results are.
When I click into the  datasheet view, look at that.
That's our first query, so here it returns  all of the different fields that I selected, and it also only returns all of the options  where the order hasn't been filled yet.
Now one of the really neat things  is here now I'm merging together customer information so data from the customers  table together with data from the orders table so it brings it all together in one view and  that's what I can pull off using a query.
Now, so far, we just used a graphical user  interface to pull off this query and it's pretty impressive what you can do, but you might want  to get your hands dirty and write a sequel query.
Down in the bottom right-hand corner, we  can see the SQL query that powered this.
When I click on SQL, right here,  I can see the actual SQL query.
So right up here, we're selecting all of these  different fields, we use a select statement, and then we call out, well, hey, I want  the first name, I want the last name, and we go through, and we identify all  of the different fields that we want.
Then next we're saying where it’s coming from, so  we're pulling it from the customers table and then we're going to join that with the orders table and  we're making that connection on the customer ID.
And then down below this is  where we have our criteria.
So, we're saying where order  and orders filled equals no.
So, this is the actual SQL query so if you  want to get your hands dirty, and especially as you want to start running some more advanced  queries, you can start experimenting with this.
Now the really neat thing is you can use  this designer to pull together some really impressive queries and then if you want  to see how it works behind the scenes, you can click into SQL and you  can see what the actual query is.
Now that we've finished entering in our query,  let's go up here and let's close out this view, and I want to save this query, so I'll click on  yes, and we're going to call this unfilled orders.
Once you're done typing in the name,  click on OK. Over on the left-hand side, you'll see a new category now for queries  and this shows our unfilled orders.
So, if you want to quickly  see all unfilled orders again, you can simply double click on that and right  now I have a view of all the unfilled orders.
Now the really neat thing is as  you go in and you add, let's say, additional customers and additional orders, if you have any unfilled orders and you run your  query, you'll immediately see them on this page.
So, let's say I have warehouse  staff and they always need to know what orders have we not finished yet.
They can simply run this query  and they'll immediately see all the orders that need their attention.
So, it's pretty powerful stuff.
Lastly, I want to show you  how you can create a report.
So, let's say that maybe management or someone  else in the organization needs to see a summary of data, or maybe for the warehouse crew instead  of having them come into this Access database, and run the query, maybe every morning  I want to print out a sheet of all the orders that they have to fulfill  and I can use a report to do that.
To create a report, just like we created a query,  let's go to the top ribbon and click on create.
Over on the right-hand side,  there's a section for reports and we can click right here to create a  report and there are a few different options.
You could use a report wizard.
You could use a report designer.
You could even start with a blank report.
So, depending on how much you want to  customize it, you have different options here.
Now I want to create a report that  shows all the unfilled orders.
So, I'll make sure to select this  query over on the left-hand side.
If, say, you wanted to create a report of  all of your customers or all of your orders, you can select those tables and then click on  report and that'll create a report of those items.
Here, with unfilled orders  selected, I’ll click on report.
This now generates a report  with all of the unfilled orders.
So here I see all of the information  that I selected in the query, and it's all formatted in a very nice  way, and here I can go over and I can see all of the details. Right up here, I  can format the report however I want.
I could go through. I can choose  themes. I can choose colors, fonts. Even down here, I can preview what  it will look like when I print it out.
Here I can see a report view and here  I can access the report designer. So, I can go through and design specifically  how I want this report to look.
So, I have quite a bit of customization.  Once you're all done configuring your report, you can close it out, and  then you can save this report.
Once you save it, it'll add a new  category over on the left-hand side, and here now I see the report here.
So once again, I can very quickly navigate between  my tables, my queries, my forms, and my reports, and just like that, we have now gone through all  of the core functionality of Microsoft Access.
This gives you all of the basics to  start building out your own databases, to run queries, to create  forms, and even to run reports.
Of course, there's a lot that you can customize.
There's a lot of advanced functionality,  but this gives you all of the basics.
The last item I want to show you  is how you can save your database.
To save, up in the top left-hand corner, click  on the file menu and then go down to save as, and here you can save it as an Access database, and just like that, we've now created our very  first database and we've saved the database.
So, congratulations, you are now proficient  in the fundamentals of designing databases.
All right, well, that's how you can  get started using Microsoft Access.
If you found this video helpful,  please give it thumbs up.
To see more videos like this in the future,  make sure to hit that subscribe button.
Also, if you want to see me cover any other  topics in the future, leave a note down below.
That is, after all, where this  video idea came from. All right, well, that's all I have for you today.
I hope you enjoyed it, and as always,  I hope to see you next time. Bye.

### 8.2 Transcript of Microsoft Access Tutorial - Beginners Level 1 (Quick Start).md

hi there jamie here today at teachers  tech hope you're having a great day today today i want to show you how to use microsoft  access so this is a beginner's tutorial in microsoft access i'll have a series of different  videos that will follow up and build on each one so today we'll go over the basics of microsoft  access making sure you know how to create your first database let's get started today  on teachers tech with microsoft access so why would you want to use microsoft access  versus microsoft excel well microsoft access is a database management software that allows you  to store an incredible amount of information and then you can create relationships between  that information so this makes it easier to find or sort what you're looking for and it  makes it simpler to use than something versus microsoft excel so what you might find after you  start to learn microsoft access is that some of the things you're doing in microsoft excel might  be best suited in microsoft access when you're looking to create that database now today's lesson  will be very simple we're just going to create a contact list inside microsoft access then we'll  create some queries and reports and forms around this information let's get started with our first  database in microsoft access everything will be time stamped in this video so what that means  if you take a look down below in the description of the video you'll see different numbers and  you can click on the time and it will take you to that part of the video very quickly all right  let's start with our microsoft access new database i already have microsoft access open here it's  part of my office 365 subscription that i have i'm going to go ahead and start a blank database  but i just want to point out something before that
uh as i go through this here today and  explain the basics after you kind of know that when i take a look at new these are all  these different templates that you can use now once you go through this this will help you  understand how the templates are made so i kind of suggest that after you learn the basics try  looking at some templates and seeing what they did because they're great to use and will  save you a lot of time all right so starting a blank database you can see that i have right  here or even if i'm at home the blank database is here these are any previous ones that i've had  open that i've been working on that it will save i'm going to go ahead and click on this and what  you'll notice right away is that it has to be saved before you continue so other things like  microsoft excel or microsoft word you just open it up and it's not saved you do have to save this  first so what i'm going to do is just call this demo and i'm going to call this contact list just  like this because that's what we're creating today now i can say where i want it to go i'm just going  to leave it into this spot right here you could click the folder and pick somewhere else if you  wanted to but i'm going to go ahead and hit create right now and we have our first database created  now when i created my first blank database here i have a table that opened up with it this  table hasn't been saved or anything yet but what i want to point up at is up top of the tab  so since this is this was created here we have these tabs up here table fields and table that  are open here that's because the table is there as we open up different objects you're going to  notice that these change now i just want to start with the different tabs up top here and if you're  familiar with microsoft you'll understand how the different tabs and ribbon works so i'm going to  start over here on the file if you ever need to go back you can see now this gets to back where we  started where i could open i can save through here i can print and do all the different things  that are very similar that to microsoft word or microsoft excel if i hit this arrow again it  brings me to here now i just want to point out the with home here you can see right away and i want  to point out the different views now as soon as i go to design view you can see it's asking me  to save my table and i can name my table here also so i'm just going to call this demo contact  here just like that and hit ok and you can see it changed if i just bring this or you can see  what it has is the name of that table is demo contact here all right so in the table design is  over here and we'll get to that a little bit later but if i can look at home now i can switch my  views and you kind of go back and forth from these views quite a bit that was design view and  then we have our data sheet view like this and
i'll explain the differences to those later if you  take a look through the the home tab and check out the ribbon you get to see everything of the sort  and filter through part through here we have our records and we have our find and we have our text  formatting so if you're familiar with microsoft uh products some of this stuff looks very  similar it can be kind of overwhelming when you see a new program like this but we're not  going to go through everything here today i'm just going to break it down to what pertains  to the simple table that we're creating today now we also do have our create uh tab up  here and if we take a look at the ribbon this is where i could create more tables and  you can create more than one table and this and then have those connected through relationships  but we'll get to that in a different video you can see where we have table design queries  and different parts of it so this is thinking about all the different things that you create  inside here we have our forms our reports macros and code as i mentioned we are going to  create a report we're going to be creating forms and queries and we already do have our  first table so this is the part of today that we'll be looking at we have external  data so with external data we can import uh something like microsoft excel so if you had a  contact list that with all the information you could bring it into microsoft access and actually  i am going to show you how to do that in today's video to save you some time so you don't have to  go through and enter all the different contacts just for an example to play with it but i'll  show you that later so this is where you're going to bring in your information we had our  have our database tools and this is where we can kind of build our relationship object dependencies  again a lot of this information here we won't get into this video today and you have your help all  right so let's get started going to our demo uh demo contact table and start designing it so i  know we already have a table here but actually what i want to do is delete this table and then  create a new one from scratch and to do this i could right click and you notice that there is  a delete right here but it's actually not going to delete because i have it open so i'll show you  what i mean so if i go ahead and hit delete it says you can't delete it now what you need to do  is make sure that this is closed down so i'm just going to hit the x here now the table is closed so  if i go ahead and hit delete now it's asking me if i want to go ahead and delete this i'm going to  say yes and now that is gone so that's you got to make sure that your table is closed before you  can delete it so now i can go up to the create tab click on table and i have a new table started  here i haven't saved anything yet and to do this i could right click over here and hit save like  this or as soon as i try to change views like i showed you before if i go to design view this  is another way to get there if i click on it and give it a name and this time i'll just call this  contact demo i'll switch around and hit okay now i have that and that table will be saved there i do  want to point out down below in the bottom right hand corner you can change your views here too so  if i you can see i can go from the datasheet back to design view there's a few different ways even  if i right click on it here i have my design view that i can switch back and forth between different  things here too so i so just so you know you can switch those very quickly in all these different  ways just by trying a few different right clicks so notice up top our table has a name here  same one contact table shows that it's saved and everything and it also created this right  across here this id we're creating a very simple contact list here so we actually don't need this  for this example i'm going to right click on this and notice i can go ahead and select delete rows  it's going to prompt me in making sure that i want to do this i'm going to go ahead and hit yes on  this again we don't need this for this example here today now at this time i'm just going to go  ahead and start creating the field names and so inside microsoft access we're going to have fields  in these tables and when we put in the person's name that's going to be the record so what is the  field name for this one well i'm going to put down
it's going to be first name so i'm just going  to go ahead and type first name like so what's the data type in it usually it's going to be short  text so this is you can see it's obvious that it's going to be short text but if i drop down you can  see there's lots of different choices like number or long text so if it was paragraphs or if you  wanted to do a number because you can actually add in here you can look for specific numbers you can  select things like date or time and you can see from hyperlink there's lots of different options  again this is a very simple database that we're creating today i'm just creating a short text  here and this is where i can give a description to this field name so i think this is pretty  self-explanatory and it's good to keep your field names self-explanatory but if you do need  to give it a description go ahead and write in there so if i go ahead and hit tab notice it goes  to the next line now so what i want to do at this point is just type in last name like so this is  going to be short text from my drop down list just like before i can select that description and  go on so i'll just keep through going through and populating uh these different ones so i just  went through finish off the fields that i need for today's example you can see like this go ahead  and hit pause on the video and just enter the ones the way i did or else if there's something  different or maybe you don't want as many just don't put in as many and then when you switch  over to the other view like i will do now to the datasheet view it's going to ask you to save it  go ahead and hit yes so at this point you can see that across the top are all the fields that we  created now just this is just like excel we can stretch out these columns if i double click in  between uh any of these it'll size out quicker to exact what it needs but this is where i enter  my records in so for an example i'll put myself in here so i put my first name i'll tab over i'll  put my next name and i can click into the spots too i'll just put make up an address here will  be this and will be uh sixth street and today will be in phoenix let's say so the city like so  and will be a z give it a zip and a phone number and so you can go through enter what you  want and i'll just give it my teachers tech email just like this so when i get to the end if  i hit enter now i have another spot for a record i just want to point out at the very bottom  if you look and it's kind of cut off for this on this computer i don't know why i should have  checked that before but we can see record and i have two of two even though i haven't entered  another one it's on the second line i can go back to one of one and as i go through you can see i  can go through and it's ready for the next one there is the ser the search so as soon as i was  typing in my name it will find what i'm looking for so the search is going to look through all  your different records that you have and you can even create a new record so if i go ahead and  hit new blank record it will go to the next line or i can do it the way i showed you when i was  done i just hit enter and went to the next line so i'm going to go enter some more information  here and you go ahead to do that too let's say we put in about three or four or maybe five in  here and then we'll go on to the next step if you want more records inside of your table  uh like these ones that i have right here you can actually import them from an excel  sheet and i have the excel sheet down below in the description if you click on it open it up and  download it and then you can import it in and i'm going to show you how to do that right now before  we go on so you have more records to work with so this is very quick to import from excel  and how i'm going to do this is just by right clicking but before i do that i'm going to  close down this table so close the table down and now what i want to do is right click here and  notice that there is import i just want to point out we can import in other ways too you can see we  can do our sources from file to excel so a lot of times what i do is just right click right here and  import and this is going to be excel so at this point i have a file on my desktop so it's going  to matter where you save this file to so if i go browse the one we want is contact demo and that's  what it will be named when i place it down below i'm going to hit open and now i want to append  a copy of the records for the table i can make a brand new table if i wanted to with it but you can  also bring it in so i have just my name in right now so if i hit append and i'm going to go to i  only have the one table so it's contact demo i'm going to hit ok and it shows me the columns and  everything have to match in this case the names that i have match exactly what i created the  table as and so if you go through you can take a look at how it's going to look i'm going to  hit next and import the table that's going to be what i want i'd like to the wizard to analyze my  table so if you want to do that i'm not going to click that i'm just going to hit finish and at  this point i'm just going to hit close it might not look like anything has been done but now if  i go and open up this table here you can see all those names that were from the excel spreadsheet  are now in this table so we'll have more records to play with and you can go through if you wanted  to remember you can size these to the way you want to make it easier for yourself to read if that's  what you're going to do and if you if you take a look at the very bottom you can see that there's  51 records from here where we could continue on now let's go over to our form and make  one of those in the database here and access so now i want to show you how to create a  form in microsoft access and what a form does for you gives you another way that you can enter a new  record into your database or you can actually go through and search and look for different records  also so how we do this is i'm just going to make sure i'm selected on this database here and  i'm going to go up to create and we've created a table from over here and now i want to create a  form so if i go ahead and click on form instantly this pops up and remember it doesn't hasn't saved  yet it's just there and i'll save it in a moment but right away if i start arrowing through going  to the next record you can see how it goes through i can even click on create a new record at this  point but i'll i'll do that a little bit more in a moment because the first thing i want to  show you are the different views and we're going to switch views just right up here there's a forum  view layout view design view i just want to show you quickly design view because you can change the  look how your form looks so if i click on design view you can see right away that all the fields  that were there pulled up from the table but you maybe want it to be capitalized here so if  i go in here i could quickly go here and start typing something else like this or i could even  change it up uh from it because these names here could be anything you want this is the information  that will be getting pulled from the table from those fields now i can even do more i could go  through if i go back to home and formatting you can see there's different just like microsoft word  i could change the font size on any of these i could stretch out if you watch and get the handles  you can see how different different ones will change the size you just have to get the right  handles here as you hover over and you can see you stretch it out you can make these shorter here  you can start changing all these things around to kind of adapt it to getting the way you want it  to look now the other thing i just want to point out really quickly here and i won't be going into  it if i go to form design there's lots of controls you can actually add into your form to take a  look at these from attachment controls to radio buttons there's lots of different choices and i'll  get into this more in a different video for what we're doing today we don't really need to change  this form too much so that was under form design now i'm going to go ahead and save this form here  so i'm just going to if i exit it it will ask me to save it or i could right click and hit save and  i'll just leave it as ok now you notice i have my tables here i have my forms if you don't see them  check to see that you're under all access objects because you might just have if you just go to  tables all you're going to do is see tables but if you go all access it will show i also have the two  opening i have my table here and i have my form here so i'm going to change my view here i'm not  going to change a lot of different looks in this but you can play around with that how you see fit  i'm going to go to my form view here just like this you can see how the first name is changed  and highlighted a little bit bigger i could go through and the first thing i want to show you you  can make uh modifications through here so see how the number ends with four or five if i wanted to  go and maybe it was going to be two three and if i go through i'm gonna check my go through and go  back to this and it was the first name mine and notice it says two three so whatever i did in the  form over here it updated my my tables with the correct information so you can make those edits  inside your form to a record and it will change it everywhere so the other thing i just want to point  out you can go through and uh and go through just like i showed you the different records and go  next record next record you can go to the end you can create a new blank record so if i start  typing in something here so if i was going to put we'll just go with tom brady here and we'll just  put tampa i don't have to fill out everything here let's say we'll just leave it there and as i go  through and i'll go next record that is going to be added to my to my record of information  so if i go back now you can see that it's there and if i entered another one i can see the  numbers that are going to be increasing here so we'll talk about we'll just say drew and we'll  go bledsoe like so and then uh we'll just leave it and then we'll enter another one and the number  keeps incr increasing we're at 54. now each time i go through and i can go through and edit those and  add more information as i uh if i needed it i had the update information so that's just a little bit  about the forms creating a form to help you input or even go through an examine and remember you can  search in here so if i search if i was looking for i'll just type my last name and notice how quickly  it opened up this view in the form so if i again if i was typing brady like so it's going to find  that record and i can enter more information for him so that's a little bit about forms and how  they connect with the tables and how you can use them to input more records or to search the  records that you have next what we're going to do under the create one we're going to create a query  based on the information the records that we have so a query is asking a question to all the records  that you have in your database and then it will give quickly give you back the answer that you  searched so i'm going to show you how to do this simple one here today and because we just have  simple information with this contact list i'm going to be under create and we're going to create  we're going to use the wizard here so i'm going to go ahead and click on this it opens up this new  query as i mentioned this is a quite a simple one so i'm going to leave it as a simple query wizard  for this example if you're following along i'm going to hit ok what is it what i'm trying to ask  here so i'm going to say i do want the first name and i'm moving it over here i want the last name  we'll say we'll say city over here i'm gonna say email so i'll just leave it like that those four  fields and when i hit next uh open the query and view the information that's all i'm gonna do i'm  gonna modify this in a moment in a different way but i'm going to hit finish and it gives me back  uh everybody just in that format that i asked well i can get more specific now on the questions  that i ask because really i haven't really asked it anything it just is giving me everything  back i'm going to go and change the view i can save this if i want here so i could save  it i could change my view this way or go back to the home but i'll go to design view and at this  point you can see these are the four fields that i chose and what i want it to look for if i go under  city here i'm just going to type phoenix here so if i just type phoenix like so click off of it  notice that it puts it in quotation marks because it knows that it's text in there if i go ahead and  run this again just click run now it's bringing back just what i was asking it i asked it hey how  many are in from phoenix out of this record and it brought me back those two so i can go ahead and  modify these even still so if i go back and i'm going to click on this view again i can bring more  in so i have my email maybe i want their phone number here so i know that's one of my fields  that i have i could drag this down into here run it again and now i have their phone number  there too so i've asked it another question and it got even more specific i'm going to go back again  and click on this so at this point you can choose whether you want the field to show or not on the  display it will still be part of the question so if i don't don't want the city there if i go ahead  and click off of it and run it notice that the city isn't there anymore but it still looked up  people from that city it's just not displaying it i just want to point out and i'm not going over  it in this tutorial but with these if you were using numbers you could be looking for things like  greater than or perform operations there's lots of different things that you could add or that  you could do in the different criteria within these queries and i'll get into that more in later  tutorials but i just wanted to point out how you can do these simple queries so now we've created  our table we've created a form and we're asking questions through queries let's end this tutorial  here today with a report in microsoft access so to end this tutorial today i want to  show you how you can create a report and so you could use this for printing or maybe  you wanted to send it to somebody as a pdf but they're quite simple to do and usually what  we're going to do is base it upon a query that we created so i wouldn't go to the table and create  a report off of that because i'd have you know if you had thousands and thousands of names  and everything that wouldn't make much sense but what i would do is go to a query that i  got the specific information that i wanted and then i'd go up to create and you can see  there's reports here report design report wizard since i have this query selected i'm just going  to go to report you could go ahead and play with the wizard if you want but i'm going to go  and click report and right away it gives me the reports here so based on the phoenix trends  that i was looking for i have it right here so i can change the view of this like i've shown  you before with other ones if i go up to view we could take a look at design view so i  could make a change here so maybe this is my i'll just say my phoenix friends just like so and  you could go through and adjust different things the way you want to change in there so the other  thing that i just if i go back to my different views you can see there's print preview so if i  go to print preview this shows me what it would be looking like if i was going to print it we can  change it to landscape here and it's telling me that it's the the width and everything on it  uh how it's fitting so we can change these different things we have our page set up we have  our margins and our size we can go ahead and hit print here and then it's going to print to you  know if you did want to print it to your printer or pdf you have those different options so i  hope you like this walk through our beginners uh tutorial of microsoft access this is a very  powerful program that can be overwhelming to a lot of people when they first see it that's why i  wanted to keep this uh simpler this tutorial here today on teachers tech let me know what you're  looking to learn in microsoft access i do plan to do a series that each one kind of advancing  through uh getting a little bit more of the features that it can do in table relationships  that you can make it even more powerful thanks for watching this time on teachers tech i'll see  you next time with more tech tips and tutorials

## 9. Source register and further reading

### Course planning and module sources

- `02_Course_Planning/ISA_Course_Outline.md` — 18-week calendar, sequence, assessments, integration links, submission rules, and final project.
- `02_Course_Planning/New outline.md` — expanded module lesson drafts and practice checks.

### Weekly module drafts included in this guide

- `02_Course_Planning/modules/Module09_Access_Basics.md`

### Supplied reference PDFs

- No app-specific PDF manual was present in the folder for this tool.

### Transcript files included in full

- `03_Transcripts/Transcript of How to use Microsoft Access - Beginner Tutorial.md`
- `03_Transcripts/Transcript of Microsoft Access Tutorial - Beginners Level 1 (Quick Start).md`

### Editorial and accuracy notes

- Video transcripts reflect their source demonstrations and may mention interface labels or features that change over time. Confirm exact controls in the installed version.
- The Excel permissions note includes feature claims that depend on account, platform, and organizational configuration; distinguish sheet protection from file encryption and sharing access.
- The two course outlines contain planning dates and draft assumptions. Follow the teacher’s confirmed calendar and syllabus where they differ.
- Source PDFs are listed as further reading and retained separately; their full pages are not duplicated into this Markdown compilation.
