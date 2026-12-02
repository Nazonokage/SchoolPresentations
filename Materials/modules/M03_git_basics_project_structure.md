# Module 3 — Git Basics + Project Structure

---

## A. Lesson Preview & Review

### At a Glance

| Item | Details |
|---|---|
| Module | 3 of 16 (Prelim term) |
| Calendar window | Week 3, Dec 14 to 18 |
| Meetings | 1 meeting of about 3 hours (the Year-End Activity on Dec 17 and a local holiday on Dec 18 may shorten or move your session) |
| Meeting split | **About 45 minutes:** concept demo. **About 2 hours:** computer lab drills. **Remaining time:** push to GitHub and fix problems |
| Estimated study time | About 3 hours in class + 2 hours after class |
| Tools needed | Git, a free GitHub account, VS Code, a terminal, internet access |
| Focus of this module | **Applying commands in the computer lab.** Every concept below is followed by something you will type |

### Learning Objectives

By the end of this module, you will be able to:

1. **Explain** the working directory, the staging area and the repository, and why a commit is a snapshot.
2. **Use** `git init`, `status`, `add`, `commit`, `log`, `diff`, `clone`, `push` and `pull` on your own project.
3. **Create** a branch, merge it, and **resolve** a simple merge conflict.
4. **Write** clear commit messages and a `.gitignore` that keeps secrets and junk out of the repository.
5. **Organize** a Python project into a predictable folder layout and **justify** the naming conventions.

### Recap of Earlier Ideas

| Idea | Where it came from |
|---|---|
| Running Python files from a terminal | Module 1 |
| Modules, packages and `__init__.py` | Module 2 |
| Virtual environments (`.venv`) and `requirements.txt` | Module 2 |
| The inventory program split into `app/`, `main.py` and JSON storage | Module 2, Lab Sheet 2 |

### What You Will Produce

A **GitHub repository** containing your Module 2 inventory project in a proper folder layout, with a `.gitignore`, a README, and a clean history of meaningful commits. You will submit the repository link.

---

## B. Main Lesson

### B1. Why Version Control?

**Version control** is a system that records every change to your files, so you can go back, compare, and work with others without overwriting each other. **Git** is the most widely used version control tool. **GitHub** is a website that stores Git repositories online. Git is the tool; GitHub is a place to keep and share your work.

| | **Git** | **GitHub** |
|---|---|---|
| What it is | Software on your computer | A website and service |
| Works offline? | Yes | No |
| Job | Tracks changes | Stores a shared copy, supports teamwork |

**Why it matters.** Without Git, projects end up with folders like `final`, `final2` and `final_REAL_v3`. With Git, one folder keeps its whole history, and you can answer "who changed this, when and why?"

**Common mistake:** thinking Git is a backup tool only. It is a *history* tool. It also does not save anything until you commit.

### B2. The Three Areas and the Commit

Git moves your changes through three areas:

```mermaid
flowchart LR
    A[Working directory<br/>your files as you edit them] -- git add --> B[Staging area<br/>changes chosen for the next commit]
    B -- git commit --> C[Repository<br/>permanent history]
    C -- git push --> D[GitHub<br/>remote copy]
    D -- git pull --> A
```

| Area | Meaning |
|---|---|
| **Working directory** | The files you see and edit |
| **Staging area** | A waiting room where you choose which changes go into the next commit |
| **Repository** | The saved history inside the hidden `.git` folder |

A **commit** is a **snapshot** of your staged files at one moment, with a message, an author and a time. It is not just "the changes"; it is a complete picture of the project that you can return to.

> **Design lens:** the staging area lets you make **small, focused commits** even when you changed several things. Small commits are easier to review, undo and understand, which makes the project more **maintainable**.

### B3. Core Commands

| Command | What it does |
|---|---|
| `git init` | Start tracking the current folder |
| `git status` | Show what changed and what is staged |
| `git add <file>` | Stage a file (`git add .` stages everything) |
| `git commit -m "message"` | Save the staged snapshot |
| `git log --oneline` | List past commits in short form |
| `git diff` | Show unstaged changes line by line |
| `git clone <url>` | Copy a remote repository to your computer |
| `git push` | Send your commits to GitHub |
| `git pull` | Bring new commits from GitHub to your computer |

**Common mistakes:**

- Using `git add .` without checking `git status` first. You may stage files that should never be committed.
- Confusing `add` and `commit`. `add` chooses; `commit` saves.

### B4. Good Commit Messages

A good message is a **short imperative summary** and covers **one change**.

| Weak | Better |
|---|---|
| `update` | `Add Inventory class with low-stock check` |
| `fixed stuff` | `Fix crash when data/items.json is missing` |
| `final version!!!` | `Document how to run the program in README` |

**Rules of thumb:**

- Start with a verb in the command form: *Add, Fix, Rename, Remove, Document*.
- Keep the first line under about 50 to 70 characters.
- If you need the word "and" twice, it is probably two commits.

**Common mistake:** committing everything at the end of the day in one giant commit. History becomes useless, and in your final project, **your Git history shows your individual contribution**.

### B5. Branching and Merging

A **branch** is a separate line of work. You can try an idea without disturbing the stable version (usually called `main`).

```mermaid
gitGraph
    commit id: "Add README"
    commit id: "Add inventory package"
    branch feature/low-stock-alert
    checkout feature/low-stock-alert
    commit id: "Change label"
    checkout main
    commit id: "Document run steps"
    merge feature/low-stock-alert
```

| Command | Meaning |
|---|---|
| `git branch` | List branches (the current one has a `*`) |
| `git switch -c feature/low-stock-alert` | Create a branch and move to it |
| `git switch main` | Go back to `main` |
| `git merge feature/low-stock-alert` | Bring that branch's work into the current branch |
| `git branch -d feature/low-stock-alert` | Delete a merged branch |

(Older guides use `git checkout`. `git switch` does the same job with a clearer name.)

**Merge conflicts.** A **conflict** happens when two branches changed the **same lines** and Git cannot decide which to keep. Git stops and marks the file:

```text
<<<<<<< HEAD
    print("Items to restock:", [item.name for item in inventory.low_stock()])
=======
    print("LOW STOCK ALERT:", [item.name for item in inventory.low_stock()])
>>>>>>> feature/low-stock-alert
```

| Marker | Meaning |
|---|---|
| `<<<<<<< HEAD` | Start of **your current branch's** version |
| `=======` | Divider |
| `>>>>>>> feature/...` | End of the **incoming branch's** version |

To resolve it: (1) edit the file so it contains exactly what you want, (2) **delete all three marker lines**, (3) `git add` the file, and (4) `git commit`. In VS Code, buttons such as *Accept Current Change*, *Accept Incoming Change* and *Accept Both Changes* appear above the conflict.

**Common mistake:** leaving the `<<<<<<<` markers in the file and committing. The code no longer runs.

### B6. `.gitignore`: What Never Goes into Git

A `.gitignore` file lists patterns of files Git should **not** track.

```text
# Python
__pycache__/
*.pyc
.venv/

# Secrets and local settings
.env

# Editor and OS files
.vscode/
.DS_Store
Thumbs.db

# Local data
data/items.json
```

| Pattern | Why it is ignored |
|---|---|
| `.venv/` | Large and machine-specific; recreate it from `requirements.txt` |
| `__pycache__/`, `*.pyc` | Automatically generated by Python |
| `.env` | May contain passwords and keys |
| `data/items.json` | Generated while the program runs, not source code |

Create `.gitignore` **before your first `git add .`**. If a file is already committed, adding it to `.gitignore` later does not remove it from history.

> **Warning:** if you ever commit a password or key, **change that password immediately**. Deleting the file in a later commit does not erase it from history, and anyone who can read the repository can still find it.

We will commit a `.env.example` (a template with fake values) so teammates know what settings exist, while the real `.env` stays private.

### B7. GitHub Basics

- A **remote** is a copy of your repository on another machine. By convention, the first one is named `origin`.
- `git push -u origin main` uploads your `main` branch and remembers the link, so later you can just type `git push`.
- A **README** (`README.md`) is the front page of a repository. It explains what the project is and how to run it.
- **Issues** (optional) are GitHub's built-in to-do list for bugs and ideas.

**Signing in.** Git for Windows normally includes a credential helper that opens a browser window to sign in to GitHub. GitHub's sign-in methods change over time, so **check the current GitHub documentation** if the prompt looks different from what you expect.

> **Shared computer warning:** on a lab PC, do not let the computer remember your GitHub login. When you finish, sign out of GitHub in the browser and remove any saved GitHub entry in Windows Credential Manager. Also prefer repository-only Git settings (`git config user.name "..."` without `--global`) so your name is not left behind for the next user.

### B8. Why Folders and Files Are Named the Way They Are

**PEP 8** is Python's style guide. These naming rules make code predictable:

| What | Convention | Example |
|---|---|---|
| Modules and packages (files, folders) | `snake_case`, short | `inventory.py`, `storage.py` |
| Functions and variables | `snake_case` | `total_value`, `find_item` |
| Classes | `PascalCase` | `Inventory`, `OutOfStockError` |
| Constants | `UPPER_SNAKE_CASE` | `LOW_STOCK_LIMIT` |

Avoid spaces and capital letters in folder names. They cause surprises across operating systems and in commands.

**A predictable layout** lets any developer open your project and know where to look:

```text
sari-sari-inventory/
├── app/                  # your code (the package from Module 2)
│   ├── __init__.py
│   ├── models.py
│   ├── inventory.py
│   └── storage.py
├── tests/                # automated tests (empty for now)
├── docs/                 # diagrams and design notes (empty for now)
├── data/                 # runtime data, ignored by Git
├── main.py               # starts the program
├── requirements.txt      # at the root, so tools can find it
├── .env.example          # template of settings, no secrets
├── .gitignore
└── README.md
```

| Item | Why it sits where it does |
|---|---|
| `__init__.py` | Makes a folder a Python package |
| `requirements.txt` at the root | `pip` and Docker (Module 5) look for it there |
| `tests/` and `docs/` | Separated from code so the app folder stays focused |
| `.env.example` | Shows the *names* of settings without exposing the values |

**Conventions vs. rules.** Some names are **required by a tool**: when you start Flask in Module 4, its default folders are `templates/` and `static/`, and Flask will not find your HTML if you name the folder `html/`. Other names, like `models/` and `controllers/`, are **team conventions**: not enforced, but chosen so everyone shares the same map. Conventions reduce arguments and make it faster for a new teammate to start.

> **Design lens:** a good layout is documentation you never have to write. It communicates the structure of the system before anyone reads a line of code.

Git does not track **empty folders**. To keep `tests/` and `docs/` in the repository before they have any files, put a placeholder file in each (a common name is `.gitkeep`).

### B9. Eight System Design Concepts Thread

None of the eight concepts is covered in this module. What this module gives you is the **foundation for teamwork and delivery**: later, your Docker setup (Module 5) and your final defense depend on a repository that someone can clone and run from scratch. Your Git history will also show your individual contribution in the final project.

---

## C. Analogies and Use Cases

### Analogies

**1. A commit is a dated page in the store's listahan (record book).**
You do not erase old pages when prices change; you write a new dated page. Anyone can flip back and see what the stock looked like last Tuesday. The staging area is like gathering the receipts you want to record before you write the page.
*Design lesson: keep history, record small meaningful changes, and describe each one.*

**2. A branch is a rough sketch of a new store layout.**
You do not rebuild the real shelves to test an idea. You draw it on paper. If the new layout works, you apply it (merge). If not, you throw away the sketch without any harm to the store.
*Design lesson: experiment safely on a branch, merge only when it works.*

**3. `.gitignore` is the "not for display" list.**
The cash box, the owner's keys and the supplier's price list stay behind the counter. The shelf in front is for customers. Passwords and `.env` files belong behind the counter.
*Design lesson: decide what is public and what is private before sharing.*

### Use Cases

**1. A team of three building a school portal.** Each member works on a separate branch (login, grades, reports) and merges into `main` when it works. When two people edit the same line, Git raises a conflict, and the team resolves it on purpose instead of silently overwriting someone's work.
*Design lesson: branches and merges turn parallel work from a risk into a routine.*

**2. An online store with an urgent bug.** A bug is discovered on the live version. A developer creates a `hotfix` branch from `main`, fixes only that bug, tests it and merges it, without touching half-finished features that live on other branches.
*Design lesson: isolating work keeps the stable version stable.*

**3. A ride-hailing startup that committed an API key.** A developer pushed a `.env` file with a secret key. The key had to be replaced, because anyone who cloned the repository could read it from history.
*Design lesson: prevent leaks with `.gitignore` and `.env.example`, and treat any leaked secret as compromised.*

---

## D. Lesson Wrap-Up / FAQs

### Key Takeaways

- **Git** tracks history on your computer; **GitHub** hosts a shared copy.
- Changes travel from **working directory** to **staging area** to **repository**, using `add` then `commit`.
- A **commit** is a snapshot with a message. Keep each commit small and its message clear.
- **Branches** let you experiment safely; **merge** combines them, and conflicts are resolved by editing the file by hand.
- Create `.gitignore` **before** the first commit; never commit `.venv/`, `__pycache__/`, `.env` or credentials.
- Use **PEP 8** naming and a predictable layout: `app/`, `tests/`, `docs/`, `requirements.txt`, `README.md`, `.env.example`.
- **Conventions** reduce arguments and onboarding time, but some names (like Flask's `templates/` and `static/`) are required by the tool.

### FAQs

**1. What is the difference between `git add` and `git commit`?**
`add` places changes into the staging area (a list of what you intend to save). `commit` saves that staged snapshot into history. Nothing is saved until you commit.

**2. My `git push` was rejected with "failed to push some refs." What do I do?**
Usually the remote has commits you do not have yet. Run `git pull`, resolve any conflict, then push again. If it is a brand-new empty repository on GitHub, check that the remote URL is correct.

**3. I accidentally committed my `.env` file. Is deleting it enough?**
No. The file remains in history. Change any password or key that was inside it immediately, add `.env` to `.gitignore`, and ask your instructor how to clean the history if needed.

**4. Why did Git open a strange text editor when I ran `git commit` without `-m`?**
Git opens an editor to type the message. If it is Vim and you are stuck, press `Esc`, type `:wq`, and press `Enter` to save and exit. To avoid it, always use `-m "message"`.

**5. Do I need to learn every Git command?**
No. The nine commands in section B3 plus branching cover almost all daily work. You will use them dozens of times in this course.

**Next up:** In **Module 4** you will start a new web project with Flask, learn how HTTP and the MVC idea work, and connect to a MySQL database through XAMPP to build a CRUD mini project.

---

## E. Guided Drills / Code Projects

> **This module is lab-first.** Open your **Module 2 project** (`lab_sheet_2`) and put it under version control.

### Lab Session Plan (about 3 hours)

| Time | Activity | Where |
|---|---|---|
| 0:00 to 0:45 | Instructor demo: three areas, commit, branch, conflict | In class |
| 0:45 to 1:30 | **Drill 1:** layout, `.gitignore`, first commits | In class (lab) |
| 1:30 to 2:15 | **Drill 2:** branch, merge, conflict | In class (lab) |
| 2:15 to 3:00 | **Drill 3 start:** create the GitHub repo and push | In class (lab) |
| After class | Finish Drill 3, polish the README, optional break assignment | After class / async |

### Drill 1 (Guided): Layout, `.gitignore` and First Commits

**Step 1.** Copy your Module 2 project to a new folder named `sari-sari-inventory`, open it in VS Code, and open a terminal inside it.

```powershell
cd sari-sari-inventory
git --version
```

```text
git version 2.43.0
```

(Your number may be different.)

**Step 2.** Tell Git who you are. On a **shared lab PC**, leave out `--global` so the setting stays in this repository only (run it after `git init` in Step 3 if you prefer). On your own computer, `--global` is fine.

```powershell
git config --global user.name "Maria Santos"
git config --global user.email "maria@example.com"
git config --global init.defaultBranch main
```

Use your own name and email.

**Step 3.** Start the repository and look at the status.

```powershell
git init
git status
```

```text
Initialized empty Git repository in .../sari-sari-inventory/.git/
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	app/
	main.py
```

(Your list may also show `requirements.txt`. If `.venv/` appears, that is why you need Step 4 first.)

**Step 4.** Create `.gitignore` with the content from section B6, **before** adding anything.

**Step 5.** Add the missing folders and files from the layout in section B8. `tests/` and `docs/` need a placeholder file so Git tracks them.

```powershell
mkdir tests, docs, data
New-Item tests\.gitkeep, docs\.gitkeep -ItemType File
Set-Content README.md "# Sari-Sari Inventory Tracker"
Set-Content .env.example "# No settings yet. Real values go in .env (never committed)."
```

```bash
mkdir -p tests docs data
touch tests/.gitkeep docs/.gitkeep
echo "# Sari-Sari Inventory Tracker" > README.md
echo "# No settings yet. Real values go in .env (never committed)." > .env.example
```

**Step 6.** Commit in **two small commits**, not one big one.

```powershell
git add .gitignore README.md
git commit -m "Add README and .gitignore"
git add .
git status --short
git commit -m "Add inventory package and main script"
git log --oneline
```

```text
A  .env.example
A  app/__init__.py
A  app/inventory.py
A  app/models.py
A  app/storage.py
A  docs/.gitkeep
A  main.py
A  requirements.txt
A  tests/.gitkeep
4c43d9d Add inventory package and main script
19effc2 Add README and .gitignore
```

Check the `git status --short` list: there should be **no** `.venv/`, `__pycache__/` or `data/items.json`. Your commit hashes (the 7-character codes) will be different.

**Step 7.** Make a change and look at it with `git diff`.

```powershell
Add-Content README.md "- Run: py main.py"
git diff
```

```text
diff --git a/README.md b/README.md
index 0e08efd..8c48d08 100644
--- a/README.md
+++ b/README.md
@@ -1 +1,2 @@
 # Sari-Sari Inventory Tracker
+- Run: py main.py
```

Lines starting with `+` were added and lines starting with `-` were removed. Then commit it:

```powershell
git commit -am "Document how to run the program"
```

(`-a` stages every already-tracked file that changed, and `-m` gives the message. It does **not** add brand-new files.)

### Drill 2 (Semi-Guided): Branch, Merge and Resolve a Conflict

**Goal:** make a conflict on purpose, so you are not afraid of it later.

**Part A: change a line on a branch.**

1. Create and switch to a branch called `feature/low-stock-alert`.
2. In `main.py`, change the text `"Low stock:"` to `"LOW STOCK ALERT:"`.
3. Commit with a clear message.

**Part B: change the same line on `main`.**

1. Switch back to `main`.
2. In `main.py`, change the same text to `"Items to restock:"`.
3. Commit with a clear message.

**Part C: merge and resolve.**

```powershell
git merge feature/low-stock-alert
```

**Expected output:**

```text
Auto-merging main.py
CONFLICT (content): Merge conflict in main.py
Automatic merge failed; fix conflicts and then commit the result.
```

1. Run `git status` and find the file marked `both modified`.
2. Open `main.py`, choose the text you want to keep, and remove **all three marker lines** (`<<<<<<<`, `=======`, `>>>>>>>`).
3. Stage the file and complete the merge:

```powershell
git add main.py
git commit -m "Merge feature/low-stock-alert into main"
git log --oneline --graph
```

```text
*   d3cb79e Merge feature/low-stock-alert into main
|\  
| * ce05d16 Change low stock label to an alert
* | b1e929e Rename low stock label to restock list
|/  
* 8a732ad Document how to run the program
* 4c43d9d Add inventory package and main script
* 19effc2 Add README and .gitignore
```

4. Delete the finished branch and confirm the program still runs:

```powershell
git branch -d feature/low-stock-alert
py main.py
```

**Checks:** no `<<<<<<<` text remains in `main.py` (search the file); `py main.py` runs without a `SyntaxError`; the graph shows two lines joining.

### Drill 3 (Challenge): Publish to GitHub and Prove It Works from a Fresh Clone

**Requirements.** Create a repository on GitHub, push your project, and verify it by cloning it into a different folder.

**Acceptance criteria:**

- The repository on GitHub shows your `app/`, `tests/`, `docs/`, `main.py`, `requirements.txt`, `.env.example`, `.gitignore` and `README.md`.
- **No** `.venv/`, `__pycache__/`, `.env` or `data/items.json` appears on GitHub.
- `README.md` has at least: a one-line description, **how to run** (create venv, install requirements, `py main.py`), and the folder structure.
- You have **at least 5 commits** with clear messages, including the merge commit from Drill 2.
- A fresh clone in a new folder runs after you create a venv and install `requirements.txt`.

**Hints (not full steps):**

- On GitHub, create a new **empty** repository (do not let it add a README, since you already have one). Copy its URL from the page and use it in `git remote add origin <that URL>`. Your URL contains **your own** GitHub username.
- The first push uses `git push -u origin main`.
- To test the fresh clone, use `git clone <URL> test-clone` in another location, then set up and run it there.

### Graded Deliverable: GitHub Repository

| Item | Details |
|---|---|
| Output | **GitHub repo link** |
| Contents | The repository meeting all acceptance criteria in Drill 3 |
| Due | By the end of Module 3's week (Dec 14 to 18), unless your instructor sets a different time |
| Submission | Paste the repository URL into the learning platform. Set visibility the way your instructor tells you (public, or private with your instructor added as a collaborator) |

**Optional break assignment (due Jan 4 to 9):** push your **Module 1 Python exercises** to a GitHub repository, with **at least 5 meaningful commits** and a README. This also gives you Git practice during the Christmas break, before Module 4 begins.

**Rubric (100 points):**

| Criteria | Points | What full marks look like |
|---|---|---|
| Repository layout and naming | 20 | Matches section B8; PEP 8 names; `tests/` and `docs/` tracked |
| `.gitignore` and no secrets or junk | 20 | `.venv/`, `__pycache__/`, `.env` and local data are not in the repository |
| Commit history | 25 | At least 5 commits, small and focused, imperative messages |
| Branch and merge | 15 | A merged branch appears in `git log --graph`; no conflict markers left |
| README | 15 | Description, run steps and structure; a fresh clone can follow it |
| Fresh clone check | 5 | Project runs from a new clone after installing `requirements.txt` |

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `'git' is not recognized` | Git not installed or terminal opened before installing | Install Git, then open a **new** terminal |
| `Author identity unknown. Please tell me who you are.` | Name and email not set | Run `git config user.name "..."` and `git config user.email "..."` |
| `warning: ... LF will be replaced by CRLF` | Windows line-ending conversion notice | Harmless for now; it appears often on Windows |
| `.venv/` appears in `git status` | `.gitignore` is missing or was created after the files were staged | Create `.gitignore`, then run `git rm -r --cached .venv` and commit |
| `fatal: not a git repository` | You are not inside the project folder | `cd` into the folder that contains the `.git` directory |
| Git opens Vim after `git commit` | No `-m` message given | Press `Esc`, type `:wq`, press `Enter`; next time use `-m` |
| `CONFLICT (content): Merge conflict in main.py` | Same lines changed on two branches | Edit the file, remove the markers, `git add`, then `git commit` |
| `error: failed to push some refs` | The remote has commits you lack, or the URL is wrong | `git pull`, resolve any conflict, then push; check `git remote -v` |
| `remote: Permission denied` or an authentication failure | Not signed in, or the repository belongs to someone else | Sign in again; check the current GitHub documentation for sign-in methods |
| `fatal: remote origin already exists` | `git remote add` was run twice | Use `git remote set-url origin <URL>` |

### Stretch Goal (optional)

Add an **issue** on GitHub titled "Add category report", then create a branch named `feature/category-report`, make a commit whose message mentions the issue number (for example, `Add category report (#1)`), and merge it. Look at how GitHub links the commit to the issue.

---

## F. Skill-Building Check

> **Use this section as the paper alternative** when computer access is not available for a session. It covers the same ideas as the lab, with no computer needed.

**Question 1.** You edit `main.py` and run `git commit -m "Fix label"` without anything else. Git reports "nothing added to commit." What is the most likely reason?

- A. The commit message was too short
- B. The change was never staged with `git add` (or `commit -a`)
- C. You must push before you can commit
- D. `main.py` is on a different branch

**Correct Answer: B**
Commits save only what is staged. D is a tempting guess, but a branch change would not cause this message; the working directory shows your edit on whichever branch you are on.

---

**Question 2.** Which `.gitignore` setup is correct for a Flask project that uses a virtual environment and a private `.env` file?

- A. `venv` and `env` only
- B. Nothing, since Git ignores unneeded files by itself
- C. `.env` and `requirements.txt`
- D. `.venv/`, `__pycache__/` and `.env`

**Correct Answer: D**
These three are machine-specific, generated, or secret. C is wrong because `requirements.txt` must be committed so others can rebuild the environment. B is false, since Git tracks everything you add unless told otherwise.

---

**Question 3.** Read this output. What does it tell you?

```text
On branch main
Changes not staged for commit:
        modified:   app/models.py

Untracked files:
        notes.txt
```

- A. `app/models.py` is staged and `notes.txt` is committed
- B. `app/models.py` is modified but not staged, and `notes.txt` is not tracked by Git
- C. Both files are ignored by `.gitignore`
- D. A merge conflict exists in `app/models.py`

**Correct Answer: B**
"Changes not staged" means edited but not added, and "Untracked" means Git has never seen the file. A confuses staged with unstaged, and D would say `both modified`.

---

**Question 4.** Which commit message is best?

- A. `Fix crash when data/items.json is missing`
- B. `changes`
- C. `I fixed the bug in the storage file today`
- D. `storage.py updated, README updated, main.py updated, tests added`

**Correct Answer: A**
It is an imperative summary of one change that says what and why. D lists several unrelated changes in one commit, which makes history harder to read and revert.

---

**Question 5.** (Design reasoning) Your team puts all code, notes, and tests in one folder with names like `Final Code v2.py`. Give two reasons why a layout such as `app/`, `tests/`, `docs/` with `snake_case` names is better design.

- A. It makes Python run faster
- B. It is required by Git
- C. It reduces the number of files
- D. It makes the project predictable, so teammates find things quickly, and names without spaces or versions work reliably across tools and systems

**Correct Answer: D**
Conventions cut onboarding time and avoid problems with spaces and duplicate versions, which is what Git history is for. A and B are false: performance is unaffected, and Git does not enforce folder names.

---

**Question 6.** (Short scenario) You just realized you pushed a file named `.env` containing a database password to a public GitHub repository. What do you do, in order?

**Model Answer:** First, **change the password immediately**, because the old one must be treated as leaked. Then add `.env` to `.gitignore`, remove the file from tracking (`git rm --cached .env`), commit the fix, and commit a `.env.example` with fake values. Finally, tell your instructor so the old commit can be cleaned up if needed. Deleting the file alone is not enough, because it remains in history.

---

**Question 7.** (Short scenario) After `git merge`, Git says `CONFLICT (content): Merge conflict in main.py`. Describe your steps to finish the merge.

**Model Answer:** Open `main.py` and find the `<<<<<<<`, `=======` and `>>>>>>>` markers. Decide which version (or combination) to keep, then delete all three marker lines. Run the program to check it works. Then `git add main.py` and `git commit -m "Merge ..."` to complete the merge.
