"""Embed one supplied, topic-linked meme image in every lesson deck."""
from __future__ import annotations

import argparse
import base64
import json
import re
import textwrap
from html import escape
from pathlib import Path


EDP_ROOT = Path(__file__).resolve().parents[1]
COURSES = {
    "EDP": (EDP_ROOT, "EDP_M{n:02}.html"),
    "ADET": (EDP_ROOT.parent / "ADET", "ADET_M{n:02}_slides.html"),
}


def meme_slide_html(course: str, assignment: dict, image_bytes: bytes) -> str:
    module = assignment["module"]
    data = base64.b64encode(image_bytes).decode("ascii")
    title = escape(assignment["title"])
    caption = escape(assignment["caption"])
    alt = escape(assignment["alt"], quote=True)
    slot = escape(assignment.get("slot", "main"))
    source = assignment.get("source", {})
    source_html = ""
    if source.get("url"):
        source_html = f' Concept reference: <a href="{escape(source["url"], quote=True)}" target="_blank" rel="noopener noreferrer">{escape(source.get("label", "source"))}</a>.'
    mime = "image/svg+xml" if assignment["image"].lower().endswith(".svg") else "image/png"
    marker = f"module-meme-visual:{course}:{module:02}:{slot}"
    return f'''<!-- {marker} -->
<section class="s"><div class="eb">Meme moment · Module {module:02}</div><h2>{title}</h2>
<div class="g2 meme-layout"><figure class="c" style="margin:0;min-width:0">
<img src="data:{mime};base64,{data}" alt="{alt}" style="display:block;width:100%;max-height:44vh;object-fit:contain;border-radius:10px">
<figcaption>{"Original meme-style visual." if mime == "image/svg+xml" else "Meme image supplied with the course materials."}{source_html}</figcaption></figure>
<div class="c"><h3>Takeaway</h3><p>{caption}</p></div></div></section>'''


def diagram_slide_html(course: str, diagram: dict) -> str:
    module = diagram["module"]
    title = escape(diagram["title"])
    caption = escape(diagram["caption"])
    nodes = diagram["nodes"]
    width, gap = 900, 30
    box_w = min(230, (width - (len(nodes) - 1) * gap) / len(nodes))
    start_x = (width - (len(nodes) * box_w + (len(nodes) - 1) * gap)) / 2
    shapes = []
    for i, label in enumerate(nodes):
        x = start_x + i * (box_w + gap)
        words = textwrap.wrap(label.replace("|", " "), width=max(12, int(box_w / 11)))[:2]
        text_y = 114 if len(words) == 1 else 100
        shapes.append(f'<rect x="{x:g}" y="66" width="{box_w}" height="116" rx="18" style="fill:var(--panel,var(--card));stroke:var(--accent,var(--ac));stroke-width:3"/>')
        for line, word in enumerate(words[:2]):
            shapes.append(f'<text x="{x + box_w/2:g}" y="{text_y + line*28}" text-anchor="middle" style="fill:var(--tx);font:700 21px var(--font-body,system-ui)">{escape(word)}</text>')
        if i < len(nodes) - 1:
            x1 = x + box_w + 3
            x2 = x + box_w + gap - 7
            shapes.append(f'<path d="M{x1:g} 124H{x2:g}m-10 -8 10 8-10 8" style="fill:none;stroke:var(--accent,var(--ac));stroke-width:4;stroke-linecap:round;stroke-linejoin:round"/>')
    marker = f"module-diagram:{course}:{module:02}"
    aria = escape(" → ".join(nodes), quote=True)
    return f'''<!-- {marker} -->
<section class="s"><div class="eb">Diagram · Module {module:02}</div><h2>{title}</h2>
<div class="c"><svg viewBox="0 0 {width} 250" role="img" aria-label="{aria}"><title>{aria}</title>{''.join(shapes)}</svg>
<p class="caption">{caption}</p></div></section>'''


def insert_after_anchor(document: str, block: str, anchor: str) -> str:
    sections = list(re.finditer(r'<section class="s"[^>]*>.*?</section>', document, re.S))
    for section in sections:
        visible = re.sub(r'<[^>]+>', ' ', section.group(0))
        visible = re.sub(r'\s+', ' ', visible)
        from html import unescape
        if anchor.casefold() in unescape(visible).casefold():
            return document[:section.end()] + "\n" + block + document[section.end():]
    for section in sections:
        if re.search(r'<div class="eb">\s*Recap\s*</div>', section.group(0), re.I):
            return document[:section.start()] + block + "\n" + document[section.start():]
    for section in sections:
        if re.search(r'<div class="eb">[^<]*(?:Activity|Assessment|Quiz)', section.group(0), re.I):
            return document[:section.start()] + block + "\n" + document[section.start():]
    if sections:
        pos = sections[-1].start()
        return document[:pos] + block + "\n" + document[pos:]
    raise ValueError("No slide section found")


def update_course(course: str) -> dict:
    root, filename_pattern = COURSES[course]
    presentation = root / "presentations"
    assignments_path = presentation / "meme-visuals.json"
    assignments = json.loads(assignments_path.read_text(encoding="utf-8"))[course]
    diagrams = json.loads((presentation / "diagram-visuals.json").read_text(encoding="utf-8"))[course]
    manifest_path = presentation / "deck-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = {entry["module"]: entry for entry in manifest}
    added_memes = 0
    added_diagrams = 0
    by_module = {entry["module"]: entry for entry in manifest}
    all_modules = sorted({item["module"] for item in assignments} | {item["module"] for item in diagrams})
    for number in all_modules:
        filename = filename_pattern.format(n=number)
        deck = presentation / filename
        if not deck.exists():
            raise FileNotFoundError(deck)
        document = deck.read_text(encoding="utf-8")
        initial_markers = set(re.findall(r'<!-- ((?:module-meme-visual|module-diagram):' + course + rf':{number:02}(?::[\w-]+)?)[ ]*-->', document))
        old_blocks = list(re.finditer(r'<!-- module-(?:meme-visual|diagram):' + course + rf':{number:02}[^>]* -->\s*<section class="s"[^>]*>.*?</section>', document, re.S))
        for match in reversed(old_blocks):
            document = document[:match.start()] + document[match.end():]
        for assignment in [item for item in assignments if item["module"] == number]:
            image_path = presentation / "assets" / "memes" / assignment["image"]
            image_bytes = image_path.read_bytes()
            block = meme_slide_html(course, assignment, image_bytes)
            document = insert_after_anchor(document, block, assignment.get("anchor", ""))
            if f"module-meme-visual:{course}:{number:02}:{assignment.get('slot','main')}" not in initial_markers:
                added_memes += 1
        for diagram in [item for item in diagrams if item["module"] == number]:
            block = diagram_slide_html(course, diagram)
            document = insert_after_anchor(document, block, diagram["anchor"])
            if f"module-diagram:{course}:{number:02}" not in initial_markers:
                added_diagrams += 1
        deck.write_text(document, encoding="utf-8")
        if number in by_module:
            by_module[number]["slides"] = len(re.findall(r'<section class="s"', document))
            by_module[number]["meme_visuals"] = [item["image"] for item in assignments if item["module"] == number]
            by_module[number]["diagram_visual"] = True
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"course": course, "decks": len(all_modules), "meme_images": len(assignments), "diagram_images": len(diagrams), "new_meme_visuals": added_memes, "new_diagram_visuals": added_diagrams}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--course", choices=["EDP", "ADET", "all"], default="all")
    args = parser.parse_args()
    courses = list(COURSES) if args.course == "all" else [args.course]
    print(json.dumps([update_course(course) for course in courses]))


if __name__ == "__main__":
    main()
