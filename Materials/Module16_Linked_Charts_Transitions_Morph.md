# Module 16: Linked Charts, Transitions & Morph

**Week 16 · Mar 29 – Apr 3, 2027 · 2 sessions (S24–S25)** · Tools: PowerPoint + Excel

---

## A. Lesson Preview & Review

Make your presentation dynamic and connected to live Excel data.

**Review:** Excel charts (Module 8) and PivotCharts (Module 13); Slide Master (Module 14).

**By the end you can:**
- Link an Excel chart to PowerPoint
- Explain transitions vs animations
- Create a **Morph** transition
- Use advanced Morph with the `!!` prefix

> **Needs:** Creating Morph requires PowerPoint 2019, PowerPoint 2021, Microsoft 365, or PowerPoint for the web. PowerPoint 2016 can only *play* Morph. Check your lab version.

---

## B. Main Lesson

### S24 – Linked Excel Charts; Transitions vs Animations

#### Paste a linked chart
1. In Excel, click the chart border → **Ctrl+C**.
2. In PowerPoint, click the slide → **Home → Paste ▾**.
3. Choose **Keep Source Formatting & Link Data** (looks like Excel) or **Use Destination Theme & Link Data** (matches PowerPoint).

| Paste option | Behaviour |
|--------------|-----------|
| Embed workbook | A copy lives inside PowerPoint; no auto-update |
| **Link Data** | Updates from the Excel file when it changes |
| Picture | Static image |

**Update a linked chart:** change the Excel data (file saved) → in PowerPoint, **Chart Design → Refresh Data**. If PowerPoint asks about links when opening: **Update Links**.  
**Keep files connected:** keep the Excel file in the same location; if moved, **File → Info → Edit Links to Files → Change Source**.

#### Transitions vs Animations
| | Transition | Animation |
|-|------------|-----------|
| What moves | The **slide change** (how a slide enters) | **Objects** on a slide (text, pictures) |
| Tab | **Transitions** | **Animations** |
| Examples | Fade, Push, Wipe, **Morph** | Appear, Fly In, Wipe, Emphasis |
| Tip | One style for the whole deck | Use sparingly |

Set **Duration** and **Advance Slide** (On Mouse Click / After). **Apply To All** for consistency.

### S25 – Morph (and project work in class)

#### Morph
Morph animates objects smoothly between two slides.
1. Create slide 1 with objects (picture, shape, text).
2. **Duplicate** the slide (right-click thumbnail → Duplicate Slide).
3. On slide 2, **move, resize, rotate or recolor** the objects.
4. Select slide 2 → **Transitions → Morph**.
5. **Effect Options**: **Objects**, **Words**, **Characters**.
6. Preview (**Transitions → Preview**) or press F5.

#### Advanced Morph: the `!!` prefix
Morph matches objects with **the same name**. When shapes are different (e.g., circle → square) rename them in the **Selection Pane** with the same name starting with `!!`:
1. **Home → Arrange → Selection Pane** (or Alt+F10).
2. Double-click the object name in the pane.
3. Rename on both slides, e.g., `!!Logo`.
4. Apply Morph on slide 2.

Morph tips: use it on 2–3 key slides only; keep the same number of objects or let new ones fade in; check **Duration** (1–2 s).

### Quick Cheatsheet
| Task | Where |
|------|-------|
| Paste linked chart | Home → Paste → Keep Source Formatting & Link Data |
| Refresh chart | Chart Design → Refresh Data |
| Edit links | File → Info → Edit Links to Files |
| Transitions | Transitions tab |
| Animations | Animations tab |
| Morph | Transitions → Morph |
| Selection Pane | Home → Arrange → Selection Pane (Alt+F10) |
| Rename for Morph | `!!Name` on both slides |

---

## C. Analogies and Use Cases

**Analogy:** Morph is like a "match cut" in a movie – objects glide smoothly from one position to another. A linked chart is a window into your Excel sheet.

**Office use:** Monthly sales reports where the chart refreshes automatically, product demos, process or timeline presentations.

---

## D. Lesson Wrap-Up / FAQs

**Key takeaways**
- Linked charts update when the Excel data changes (files must stay connected).
- Transitions affect slide changes; animations affect objects.
- Morph needs similar objects on two consecutive slides.
- Use `!!` names for objects that look different but should morph into each other.

**FAQs**
1. **Chart doesn't update.** Re-save Excel; in PowerPoint use Refresh Data or Edit Links to Files → Update Now.
2. **"Linked file isn't available."** The Excel file moved or was renamed – use Change Source.
3. **Morph button is missing.** Old PowerPoint version (2016 or earlier can't create it) – use Fade/Push instead.
4. **Morph doesn't move objects.** Objects have different names or types – rename with `!!`.
5. **Too many effects.** Keep to one transition style plus Morph on key slides.

---

## E. Step-by-Step Practice Guide

**Goal:** Link an Excel chart and create Morph transitions. **Time:** 70 minutes across S24–S25.

### Part 1 – Prepare the Excel chart (S24)
1. Open Excel; use your payroll or pivot data or create `Surname_SalesData.xlsx`: Month / Sales (Jan–Jun).
2. Create a **column chart** with a title `Monthly Sales`.
3. **Save** the file in your `Surname_OfficeInAFolder\Excel` folder; keep it open.

### Part 2 – Link the chart in PowerPoint
1. Open `Surname_Activity13.pptx` → save as `Surname_Activity14`.
2. Add a **Title Only** slide: `Sales Performance`.
3. In Excel: click the chart border → **Ctrl+C**.
4. In PowerPoint: **Home → Paste ▾ → Keep Source Formatting & Link Data**.
5. Resize the chart so it fits; save PowerPoint.

### Part 3 – Test the link
1. In Excel, change one month's value (e.g., Mar 9000 → 20000) and **Ctrl+S**.
2. In PowerPoint: click the chart → **Chart Design → Refresh Data**.

✔ **Check:** The bar updates. If not: **File → Info → Edit Links to Files → Update Now**.

### Part 4 – Transitions and animations
1. **Transitions → Fade** → **Apply To All**.
2. On one slide select a text box → **Animations → Appear** or **Fade**. Check **Animation Pane**.
3. Press F5; notice the difference: transition = slide change; animation = object.

### Part 5 – Basic Morph (S25)
1. Add a new slide `Title Only` named "Our Growth".
2. Insert a **circle** on the left and a text box; set a bold color.
3. **Duplicate** the slide.
4. On slide 2 move the circle to the right, enlarge it, change color, and change the text.
5. Select slide 2 → **Transitions → Morph** → press **Preview**.

### Part 6 – Advanced Morph with `!!`
1. New slide: insert an **oval** (blue). Duplicate the slide.
2. On slide 2 delete the oval and insert a **rectangle** at a different place.
3. Open **Selection Pane** (Alt+F10); rename the oval on slide 1 to `!!Shape1`, rename the rectangle on slide 2 to `!!Shape1`.
4. Select slide 2 → **Transitions → Morph** → Preview. The oval should morph into the rectangle.

### Part 7 – Project work (S25)
1. Open your project brief in Teams.
2. Start your PowerPoint using your Slide Master; add your office intro slides.
3. Insert your linked Excel chart and at least one Morph transition (these are project requirements).

### Part 8 – Submit
Turn in `Surname_Activity14.pptx` (and the Excel file used for the link).

### Part 9 – Extension (optional): Rotating Wheel Morph

**Goal:** Use Morph to build a "rotating wheel" menu transition. **Time:** 45–60 minutes. **Needs:** one background photo and a free gear sound effect (WAV).
*Based on the teacher's sample video guide (https://youtu.be/8ekBOCJYzrQ), adapted into steps.*

**A. Background and gradient mask**
1. New blank presentation → save `Surname_Activity14_Wheel`. Cut your prepared photo to the clipboard (**Ctrl+X** in the picture editor/File Explorer image viewer or copy it with Ctrl+C).
2. Right-click the slide → **Format Background → Picture or texture fill → Clipboard**.
3. **Insert → Shapes → Rectangle** → drag to cover the whole slide → **Shape Outline → No Outline**.
4. **Format Shape → Fill → Gradient fill**. Delete the two middle gradient stops so only two remain.
5. Set **both stops to black**. Left stop: transparency **0%** (100% opaque), position about **20%**. Right stop: transparency **70%** (30% opaque).

✔ **Check:** The photo fades smoothly to dark on one side, so text will be readable.

**B. Build the wheel**
1. **Insert → Shapes → Flowchart → Connector (circle)**. Hold **Shift** and drag a large circle with its center **slightly to the right** of the slide.
2. **Format Shape:** Fill = **Slide background fill**; Outline = **white, 1 pt**; Effects → **Shadow** to the right (size about 103%, blur 12 pt – adjust until it looks like the video).
3. Type each menu title as a **separate text box** and place them around the circle **in clockwise order** (e.g., Home, About, Services, Contact). Rotate each text box so it follows the wheel.
4. Insert a **second, smaller circle** in the center: Fill = **Slide background fill**, **No Outline**, same shadow (smaller size, blur 12).
5. **Group** the big circle and all text boxes (**do not include the small center circle**) so they rotate together.
6. Open **Selection Pane** (Alt+F10) and rename: `!!Wheel` (group) and `!!Center` (small circle).

**C. Rotation with Morph**
1. **Duplicate** the slide (right-click thumbnail → Duplicate Slide).
2. On slide 2, change the background to the next photo (Format Background → Picture → Clipboard).
3. Rotate the `!!Wheel` group **counterclockwise 90°** (Shape Format → Rotate, or type -90 in Format Shape → Size → Rotation) so the next title is horizontal.
4. Rotate `!!Center` **clockwise 45°**.
5. Select slide 2 → **Transitions → Morph** → Preview.
6. Repeat for slide 3, 4… increasing the angles each time (wheel −90° more, center +45° more).

**D. Text that slides in and out**
1. On slide 1 place the text for slide 2 **below the slide edge** (outside the visible area).
2. On slide 2: put slide 1's text **above** the slide edge, and the text for slide 3 **below** the edge.
3. Continue for the other slides: previous text above, next text below. With Morph, the titles will glide up through the visible area.

**E. Gear sound (optional)**
1. Download a free gear/click sound from a free-sound website (check the license – use only sounds that are free to use).
2. If needed convert it to **WAV** (PowerPoint's transition sound list takes WAV files).
3. Select all slides except the first → **Transitions → Sound → Other Sound…** → choose the WAV → OK.
4. Press **F5** to test.

✔ **Check:** Each slide turns the wheel and the text glides in; the sound plays on every transition.

> **Troubleshooting:** If objects jump instead of rotate, the names don't match – rename with the same `!!` name on every slide. If text flies in from the wrong side, check it is outside the slide edge on the correct slide.

### Troubleshooting
| Problem | Fix |
|---------|-----|
| Link breaks after moving files | Keep Excel and PPT in the same folder; Edit Links to Files → Change Source |
| Morph shows only Fade | Objects don't match; use `!!` names |
| Chart looks different | Use "Use Destination Theme" next time |
| Preview isn't working | Press F5 and click to advance |

---

## F. Skill-Building Check

1. What special prefix enables advanced Morph between different shapes? **!!**
2. Which Paste option keeps the chart connected to Excel? **Keep Source Formatting & Link Data (or Use Destination Theme & Link Data)**
3. True or False: A transition changes how slides appear; an animation moves objects on a slide. **True**
4. Where do you rename objects for Morph? **Selection Pane**
5. Which versions of PowerPoint can *create* Morph? **PowerPoint 2019, 2021, Microsoft 365 and PowerPoint for the web (2016 can only play it)**

---

## G. Sources & Further Learning

*Checked online on November 26, 2026. Links are for the teacher and students as the basis for this module.*

**Official (Microsoft Support)**
- [Use the Morph transition in PowerPoint](https://support.microsoft.com/en-us/PowerPoint/training/use-the-morph-transition-in-powerpoint)
- [Morph transition: Tips and tricks (the !! naming trick)](https://support.microsoft.com/en-US/PowerPoint/morph-transition-tips-and-tricks)
- [Copy from Excel to another Office program (paste options, link chart/data)](https://support.microsoft.com/en-au/word/copy-from-excel-to-another-office-program)
- [Import content from other applications into PowerPoint (linked vs embedded)](https://support.microsoft.com/en-US/PowerPoint/import-content-from-other-applications-into-powerpoint)

**Video tutorials and guides**
- [Teacher's sample guide – rotating wheel Morph transition (YouTube)](https://youtu.be/8ekBOCJYzrQ)
- [Kevin Stratvert – The Absolute BEST PowerPoint Transition: Morph](https://kevinstratvert.com/2021/06/21/the-absolute-best-powerpoint-transition-morph/)
- [Kevin Stratvert – Microsoft PowerPoint Tutorial: Basics to Professional Presentations (covers Morph, speaker notes, presenting)](https://classcentral.com/course/youtube-powerpoint-tutorial-for-beginners-365784)

> **Note:** *Part 9 follows the teacher's sample video; I could not open the video myself, so the steps come from the transcript supplied and the exact shadow values may need adjusting.*
>
> **Correction to check against your lab:** Microsoft says you can *create and play* Morph in PowerPoint **2019, 2021, Microsoft 365 and PowerPoint for the web**; PowerPoint 2016 can only *play* it, and 2013 shows a Fade instead. Also, a linked chart needs the source Excel file to stay available on your computer or network.
