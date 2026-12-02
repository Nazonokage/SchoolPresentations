"""Insert the shared JavaScript-course video slide into both opening decks."""
from __future__ import annotations

import re
import json
from pathlib import Path


EDP_ROOT = Path(__file__).resolve().parents[1]
COURSES = {
    "EDP": (EDP_ROOT / "presentations" / "EDP_M01.html", 1),
    "ADET": (EDP_ROOT.parent / "ADET" / "presentations" / "ADET_M00_slides.html", 0),
}


def slide_html(course: str, module: int) -> str:
    return f'''<!-- intro-video:{course}:{module:02} -->
<section class="s"><div class="eb">Meme break · Module {module:02}</div>
<h2>Hope we don't end up like this</h2>
<div class="g2 meme-layout">
  <figure class="c" style="margin:0;min-width:0">
    <video controls preload="metadata" playsinline aria-label="Short JavaScript developer meme clip" style="display:block;width:100%;max-height:52vh;object-fit:contain;border-radius:10px">
      <source src="assets/videos/jsdevbeggar.mp4" type="video/mp4">
      Your browser cannot play this MP4 video.
    </video>
    <figcaption>Play the clip from this slide.</figcaption>
  </figure>
  <div class="c"><h3>Takeaway</h3>
    <p>Build a small project, run it often, and ask for help before the deadline. Progress you can demonstrate beats a last-minute panic.</p>
  </div>
</div></section>'''


def update(course: str, deck: Path, module: int) -> None:
    document = deck.read_text(encoding="utf-8")
    marker = f"intro-video:{course}:{module:02}"
    document = re.sub(
        r"<!-- intro-video:" + re.escape(course) + rf":{module:02} -->\s*<section class=\"s\"[^>]*>.*?</section>\s*",
        "",
        document,
        count=1,
        flags=re.S,
    )
    meme_marker = f"<!-- module-meme-visual:{course}:{module:02}:why-js -->"
    start = document.find(meme_marker)
    if start < 0:
        raise ValueError(f"Missing introduction meme marker: {meme_marker}")
    end = document.find("</section>", start)
    if end < 0:
        raise ValueError(f"Could not find the end of the JavaScript-platform meme in {deck}")
    end += len("</section>")
    block = slide_html(course, module)
    document = document[:end] + "\n" + block + "\n" + document[end:]
    deck.write_text(document, encoding="utf-8")


for course, (deck, module) in COURSES.items():
    if not deck.exists() and course == "ADET":
        continue
    if not deck.exists():
        raise FileNotFoundError(deck)
    if not (deck.parent / "assets" / "videos" / "jsdevbeggar.mp4").exists():
        raise FileNotFoundError(deck.parent / "assets" / "videos" / "jsdevbeggar.mp4")
    update(course, deck, module)
    manifest_path = deck.parent / "deck-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entry = next((item for item in manifest if item.get("file") == deck.name), None)
    if entry is not None:
        entry["slides"] = len(re.findall(r'<section class="s"', deck.read_text(encoding="utf-8")))
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {course}: {deck.name}")
