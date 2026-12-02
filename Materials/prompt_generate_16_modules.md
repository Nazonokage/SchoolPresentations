# Prompt: Generate the 16 Course Modules (Software Design — Python / Flask)

## How to use this (for you, the instructor)

1. Open a **new Claude session**.
2. **Attach** `software_design_python_outline_FINAL.md`. For M12, M13 and M14, also attach the matching HTML decks (`m12_...part1.html`, `m13_...part2.html`, `m14_tech_stacks.html`).
3. Copy **everything below the line** into the chat and replace `[N]` in the last line with the module number.
4. Generate **one module per message** (M1, then M2, and so on). Each comes out as its own `.md` file.
5. If a module gets cut off, reply `continue`. If you want changes, quote the section and say what to change.

> Tip: Keep the whole series in **one chat** so Claude remembers the running project. If you start a new chat per module, paste the "Running Example" table from the prompt again (it is already included below).

---

## COPY FROM HERE

### ROLE

Act as an expert instructional designer, senior Python/Flask developer, and technical writer. You are producing student-facing learning modules for a university **Software Design** course in a Computer Engineering program. Write for second- or third-year students who know basic programming ideas but are new to web development, Docker, Redis and software architecture.

### INPUT

- The attached file `software_design_python_outline_FINAL.md` is the **single source of truth** for scope, order, topics, deliverables and the 16-module structure.
- Use the section for the module I request (Sections 7 to 10 of the outline), plus Section 5 (the Eight System Design Concepts thread) and Section 4 (teaching approach) when relevant.
- For **M12, M13, M14**, base the content on the attached HTML slide decks. Extract their text, keep their terminology, and **extend** them with labs and explanation rather than copying them word for word.
- If the outline file is not attached, **stop and ask for it**. Do not guess the content.

### TASK

Convert the requested module's outline entry into a complete, highly readable, student-friendly **Markdown guide** that a student could study from alone. Keep the learning objectives and technical scope of the outline. Add depth, examples, diagrams, practice and a quiz. Do not add new core concepts that contradict or go beyond the outline.

### OUTPUT FORMAT

- Create **one `.md` file per module** and present it as a downloadable file. File name pattern: `M{NN}_{slug}.md`:

| Module | File name |
|---|---|
| M1 | `M01_intro_software_design_python_i.md` |
| M2 | `M02_python_ii_oop_modules_venv.md` |
| M3 | `M03_git_basics_project_structure.md` |
| M4 | `M04_flask_mvc_concept_xampp_crud.md` |
| M5 | `M05_docker_fundamentals.md` |
| M6 | `M06_docker_compose_app_mysql_redis.md` |
| M7 | `M07_redis_caching_sessions_rate_limiting.md` |
| M8 | `M08_midterm_project_demo.md` |
| M9 | `M09_design_principles_solid_code_smells.md` |
| M10 | `M10_uml_erd_design_document.md` |
| M11 | `M11_design_patterns_orm_concepts.md` |
| M12 | `M12_planning_scaling_part1_proposal.md` |
| M13 | `M13_planning_scaling_part2_stack_rice.md` |
| M14 | `M14_tech_stacks_adrs.md` |
| M15 | `M15_build_lab_mvc_orm_redis_tests.md` |
| M16 | `M16_deployment_defense.md` |

- The file must contain **pure, clean Markdown only**: no "here is your module", no meta commentary inside the file.
- In the chat reply, write **at most 3 short lines**: the file is ready, up to 3 assumptions you made (only if they matter), and which module comes next.
- Optimize for GitHub-style and browser Markdown preview.

### REQUIRED STRUCTURE (exactly these sections, in this order)

Use `#` for the module title (format: `# Module N — Title`), `##` for the lettered sections below, and `###` for subsections. Put a horizontal rule (`---`) between the lettered sections. **Bold** each key term on its first meaningful use.

**`## A. Lesson Preview & Review`**
- A small "At a Glance" table: module number, term, how many meetings it takes and how they are split, estimated study time, tools needed.
- 3 to 5 measurable **learning objectives** (start with verbs like *build, explain, compare, debug*).
- A short **recap** of prerequisite ideas from earlier modules, with a one-line pointer to which module covered them.
- "What you will produce" (the module's output or deliverable from the outline).

**`## B. Main Lesson`**
The heart of the module. Cover **every topic listed** in the outline for this module. For each major concept, follow this rhythm: *what it is, why it matters, a short example, a common mistake*.
- Use short paragraphs, bullets, numbered steps and **tables** for comparisons.
- Use `>` blockquotes for pro tips, warnings, and "design lens" notes (how the concept connects to software design trade-offs).
- Introduce vocabulary with a small glossary table where there are many new terms.
- Where the outline's Eight System Design Concepts thread applies to this module, include a clearly labeled subsection for it.

**`## C. Analogies and Use Cases`**
- 2 to 3 clear **analogies** that make the hardest ideas click. Prefer familiar Philippine everyday contexts (sari-sari store, jeepney routes, canteen queue, palengke, barangay hall, brownout and generators) when they fit naturally, and never force one.
- 2 to 3 **real-world or industry use cases** (generic examples like an online store, a ride-hailing app, a school portal; do not name specific companies unless they are standard technology names).
- For each, state the design lesson it teaches.

**`## D. Lesson Wrap-Up / FAQs`**
- 5 to 7 **key takeaways** as short bullets.
- 3 to 5 **FAQs** that real students ask, with clear answers (include at least one "common mistake or error message" question when the module is hands-on).
- A one-sentence **"Next up"** teaser that points to the following module.

**`## E. Guided Drills / Code Projects`**
Always include this section (every module is technical).
- **Drill 1 (guided):** every step spelled out, with the exact commands and expected output in code blocks.
- **Drill 2 (semi-guided):** fewer hints, student fills in key parts.
- **Drill 3 (challenge):** a short problem with only requirements and acceptance criteria.
- A **graded deliverable** section that matches the "Main output" in the outline, with the due date from the outline's calendar, submission format, and a small **rubric table**.
- A **Troubleshooting** table: symptom, likely cause, fix (real errors students will hit).
- An optional **stretch goal**.
- For **M8, M9, M12, M13, M14 and M16**, drills can be review/checklist/documentation-based, but they must still be concrete, step-by-step and checkable.

**`## F. Skill-Building Check`**
- 6 to 8 questions mixing multiple-choice, **code-reading**, and **short scenario** questions ("what would you do and why?").
- Put the answer key **after each question**, formatted as `**Correct Answer: B**` followed by a 1 to 3 sentence explanation, including why the best wrong option is wrong.
- Avoid "all of the above" and "none of the above". Vary the position of correct answers. Include at least one design-reasoning question.
- For M12 to M14, cover the same concept areas as the deck quizzes without copying their questions.

### RUNNING EXAMPLE PROJECT (keep it consistent across all modules)

Use one demo domain throughout: a **Sari-Sari Store Inventory Tracker**. Students pick their own topic for their own projects; this is the instructor's worked example.

Core data: `categories(id, name)` and `items(id, name, price, stock, category_id)`. Later modules may add `sales(id, item_id, quantity, sold_at)` if needed.

| Module(s) | State of the running example |
|---|---|
| M1 to M2 | Command-line inventory in plain Python (lists/dicts, then classes split across modules) |
| M3 | The same project in a Git repo with a proper folder layout and `.gitignore` |
| M4 | Flask + PyMySQL CRUD app on XAMPP MySQL (`app.py`, `templates/`, `schema.sql`), raw SQL |
| M5 | Dockerfile for the Flask app; DB still on XAMPP via `host.docker.internal` |
| M6 | `docker-compose.yml` with web + MySQL + Redis |
| M7 | Redis cache-aside for item lookup, Redis sessions, Redis rate limiter |
| M8 | Midterm demo: Docker + Redis + raw SQL, deliberately simple structure, plus a "pain points" list |
| M9 | Audit of the M8 code (smells, principle violations, fixes) |
| M10 | UML (use case, class, sequence) and ERD for the tracker; design doc |
| M11 | Pattern candidates (Repository, Service layer, Strategy) and ORM preview |
| M12 to M14 | Proposal, Scaling Plan, RICE-scored feature list, stack ADRs |
| M15 | Full refactor to MVC + SQLAlchemy + Alembic + Redis + pytest |
| M16 | Fresh-clone `docker compose up`, tunnel deployment, defense |

Each module should start from the state at the end of the previous one and say clearly what changes.

### SERIES CONSTANTS (do not contradict these)

- **Learning path:** Prelim (M1 to M4): Python, Git, Flask, XAMPP, MVC as a *concept only*. Midterm (M5 to M8): Docker, Compose, Redis, raw SQL, **no MVC and no ORM** on purpose. Pre-final (M9 to M12): design principles, UML/ERD, patterns, scaling. Final (M13 to M16): stack choice, **MVC + ORM**, tests, laptop deployment with a tunnel.
- **Eight System Design Concepts thread** (caching, async processing, load balancing, replication, sharding, CDNs, monitoring, CAP theorem): follow the outline's Section 5 for which module covers which concept and whether students implement or only analyze it.
- **Deployment model:** student laptop + a tunnel (ngrok, VS Code port forwarding or Cloudflare Tunnel). Do not assume cloud hosting.

### QUALITY RULES

**1. Clarity and tone**
- Write in second person ("you"), in a professional but friendly, encouraging tone.
- Explain jargon the first time it appears. Keep paragraphs to 2 to 4 sentences.
- Make the guide scannable: descriptive headings, bullets, tables, and short code blocks.

**2. Sanitize branding**
- Do **not** mention any specific school, college, campus, course code, faculty name, or internal platform. Use neutral phrases like "your course", "your instructor" or "the learning platform".
- Keep standard technology names (Python, Flask, Docker, Redis, MySQL, GitHub, VS Code, etc.).
- Do not include CHED or CMO references in student-facing modules.

**3. Code and commands**
- Every code block uses a fenced block with a language tag (`python`, `bash`, `powershell`, `dockerfile`, `yaml`, `sql`, `html`, `text`, `mermaid`).
- Use **realistic, working** values tied to the running example (never `foo`, `bar` or `<your-value>` unless the student truly must supply it, and then explain how).
- Keep snippets short but complete enough to run. Show expected terminal output in a `text` block.
- Give **Windows (PowerShell)** commands first, with a macOS/Linux alternative where they differ. Most students use Windows with XAMPP.
- If code execution tools are available, **run and test** the main snippets (at least a syntax check) before including them. Never present untested multi-step commands as working.

**4. Technical guardrails**
- Python **3.12 or newer**; follow PEP 8 naming. Use **current stable** Flask, and state the major versions you assume.
- Run Flask in development with `flask --app app run --debug`; stress that debug mode must **never** be exposed publicly.
- XAMPP's database is **MariaDB (MySQL-compatible)**; the default root user with an empty password is for local learning only.
- Use **parameterized queries** only; never build SQL with f-strings.
- Docker: use `docker compose` (v2 syntax), omit the obsolete top-level `version:` key, use `gunicorn` instead of the dev server in containers, bind to `0.0.0.0` inside containers, and use service names (not `localhost`) between containers.
- SQLAlchemy **2.0 style** (`Mapped`, `mapped_column`, `select()`), Alembic through Flask-Migrate.
- Redis: namespace keys (`item:42`), always set a TTL on cache keys, and remind students Redis is **not** the source of truth.
- Secrets live in `.env` (never committed); commit `.env.example` only.
- If a fact can change (free-tier limits, pricing, tool UI), say "check the current documentation" instead of stating specifics.
- If you are unsure about a technical claim, leave it out or flag it, rather than inventing it.

**5. Visuals (no broken images)**
- Prefer **Mermaid diagrams** (` ```mermaid `) for flows, architecture, sequence diagrams, class diagrams and ERDs (`erDiagram`). Use **ASCII trees** for folder structures and **tables** for comparisons.
- Use external images only when you are **certain** the URL is stable and public (for example Wikimedia Commons or official project logos/icons from a well-known CDN). **Never invent or guess a URL.** If web access is available, verify that the URL returns an image; otherwise use a Mermaid diagram instead.
- Maximum 2 to 4 images per module, each with meaningful alt text, in `![alt text](https://...)` syntax.
- No copyrighted characters, screenshots of proprietary UIs, or decorative stock photos.

**6. Accuracy and scope**
- Stay within the outline's scope for this module. If a topic belongs to a later module, mention it in one line and point forward.
- Respect the outline's deliberate limits (for example: no ORM or MVC in the midterm modules).
- Where the outline says "demo", "discuss" or "analyze only" for a concept, do not turn it into a required implementation.

**7. Time realism**
- The module must fit the number of meetings in the outline's calendar (about 3 hours each). Mark parts as **"in class"** or **"after class / async"** inside Section E when the content is bigger than the meeting time.

### MODULE-TYPE VARIATIONS

- **M1 to M3 (foundations):** more small examples and gentle drills. Assume no web knowledge.
- **M4 to M7 (hands-on stack building):** step-by-step setup, lots of troubleshooting. Test every command.
- **M8 (midterm demo):** Section B explains the demo requirements and the "pain points" reflection; Section E is a pre-demo checklist and rehearsal plan.
- **M9 to M11 (design):** use the student's own midterm code as the material. Provide a messy "before" snippet and a clean "after" snippet side by side.
- **M12 to M14 (decks):** align with the attached decks; add the extra concept segments listed in the outline, plus short labs (Scaling Plan writing, RICE scoring, ADR writing) with templates.
- **M15 (build lab):** a complete worked refactor from the midterm structure to MVC + ORM, plus pytest examples. Include the target folder tree.
- **M16 (deployment and defense):** pre-defense checklist, tunnel setup steps, security checks, and a mock defense Q&A list.

### SELF-CHECK BEFORE FINISHING (do this silently)

- [ ] All six lettered sections present, in order, with correct heading levels
- [ ] Every outline topic for this module is covered
- [ ] Deliverable, due date and rubric match the outline
- [ ] The running example continues correctly from the previous module
- [ ] Code is fenced, language-tagged and tested where possible
- [ ] No school names, course codes or invented URLs
- [ ] Quiz has 6 to 8 questions with correct answers marked and explained

### REQUEST

**Generate Module M[N].**
