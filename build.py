#!/usr/bin/env python3
"""Run after editing data/projects.json:  python3 build.py
Writes assets/projects.js, creates/refreshes placeholder pages (never touches a submitted page)
and rebuilds student-kit.zip."""
import html, json, pathlib, zipfile

root = pathlib.Path(__file__).parent
data = json.loads((root / "data/projects.json").read_text(encoding="utf-8"))
for p in data["projects"]:
    key = "".join(ch for ch in p["product"].lower() if ch.isalnum())
    p["logo"] = next((f"assets/logos/{key}{e}" for e in (".svg", ".png") if (root / f"assets/logos/{key}{e}").exists()), "")
for p in data["projects"]:
    # one key visual per project, used on the home page and at the top of its page
    if not p["cover"]:
        p["cover"] = next((f"img/cover.{e}" for e in ("mp4", "webp", "gif", "png", "jpg", "svg")
                           if (root / "projects" / p["slug"] / f"img/cover.{e}").exists()), "")
(root / "assets/projects.js").write_text(
    "window.SHOWCASE=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

MARK = "<!-- placeholder -->"
L1 = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
L2 = L1 + " Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
H = "Lorem ipsum dolor sit amet"


def cols(*titles):
    return '<div class="cols">' + "".join(f"<div><h3>{t}</h3><p>{L2}</p></div>" for t in titles) + "</div>"


def slot(title, kind="wide"):
    return f'<figure><div class="slot {kind}"><b>{title}</b></div><figcaption>{L1}</figcaption></figure>'


def phones(*titles):
    return '<div class="phones">' + "".join(slot(t, "phone") for t in titles) + "</div>"


def block(title, inner):
    return f"<div><h3>{title}</h3>{inner}</div>"


def option(title):
    pros = "".join(f"<div><h4>{t}</h4><ul><li>{L1}</li><li>{L1}</li></ul></div>" for t in ("Advantages", "Disadvantages"))
    return (f'<div class="option"><div><h3>{title}</h3><p>{L1}</p></div>'
            f'{phones("Wireframe", "Wireframe")}<div class="pros">{pros}</div></div>')


BRIEF = {'background': (['The product, and who uses it', 'The user and the situation', 'What you did: methods, how many people', 'The main insights'], ['Screenshots of the product today', 'Photos from interviews or observation', 'Video clips of people using the product', 'Charts from data or a survey', 'Current flow, screen map, affinity map']), 'problem': (['The problem in one or two sentences', 'Where and when it happens', 'Other problems found, and their priority', 'Assumptions and Jobs To Be Done'], ['Annotated screenshots', 'Journey map with the pain points', 'Priority matrix', 'Quotes, app reviews, charts', 'Video of the moment it fails']), 'design': (['Each option and its goal', 'Key design decisions', 'Advantages and disadvantages', 'Why you chose this direction'], ['Sketches, Crazy 8, wireframes', 'Flow and screen diagrams', 'Mockups and components', 'Animations of transitions and behaviour', 'Prototype video']), 'testing': (['Who tested, and which tasks', 'What happened', 'What you changed', 'Success and failure measures'], ['Photos or video of test sessions', 'Before and after screens', 'Animation of the fix', 'Results charts and tables'])}


def brief(k):
    cols = "".join(f"<div><h4>{t}</h4><ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>"
                   for t, items in zip(("Text", "Visuals"), BRIEF[k]))
    return f'<aside class="brief" aria-label="What can go in this part">{cols}</aside>'


def section(n, ident, name, *blocks):
    cls = ' class="dark"' if ident == "testing" else ""
    return (f'<section id="{ident}"{cls}><div class="wrap">\n'
            f'  <div class="head"><div class="stage"><b>{n}</b>{name}</div><h2>{H}</h2></div>\n'
            f'  <div class="body"><div class="col">\n' + brief(ident) + "\n" + "\n".join(blocks) + "\n  </div></div>\n</div></section>\n")


BODY = (
    section(1, "background", "Background &amp; research",
            block("Overview", cols("The product", "The user", "What we did")),
            block("The product today", phones("Current screen", "Current screen", "Current screen")),
            block("Research", cols("Method", "Method")),
            block("Research video", slot("Research video", "video-slot")),
            block("Data", slot("Data and charts")),
            block("Insights", '<div class="ins">' + "".join(f"<article><h3>Insight {i}</h3><p>{L1}</p></article>" for i in (1, 2, 3)) + "</div>"))
    + section(2, "problem", "The problem",
              block("Problem statement", f"<p>{L2}</p>"),
              block("Problems by priority", '<ul class="rows">' + "".join(
                  f'<li><h3>Problem {c}</h3><span class="pill{y}">{t}</span><span class="res">{L1}</span></li>'
                  for c, t, y in (("A", "Chosen", " yes"), ("B", "Later", ""), ("C", "Out of scope", ""))) + "</ul>"),
              block("Evidence", slot("Evidence: quote, video or data")))
    + section(3, "design", "Design",
              block("Sketches", slot("Sketches")),
              option("Option A"),
              option("Option B"),
              block("Prototype and animations", slot("Prototype video or animation", "video-slot")),
              block("Final screens", phones("Screen", "Screen", "Screen")))
    + section(4, "testing", "Testing &amp; measurement",
              block("Testing", cols("The test", "What happened", "What changed")),
              block("Before and after", slot("Test video or before and after", "video-slot")),
              block("Measurement", cols("Success measure", "Failure measure")))
)

for p in data["projects"]:
    page = root / "projects" / p["slug"] / "index.html"
    if page.exists() and MARK not in page.read_text(encoding="utf-8"):
        continue
    names = ", ".join(s[0] for s in p["students"])
    product = html.escape(p["product"])
    screens = phones("Key screen", "Second screen", "Third screen")
    page.parent.mkdir(parents=True, exist_ok=True)
    src = html.escape(p["cover"])
    if not src:
        media = '<div class="slot video-slot"><b>Key visual: image, video or animation</b></div>'
    elif src.endswith((".mp4", ".webm")):
        media = f'<video src="{src}" autoplay muted loop playsinline></video>'
    else:
        media = f'<img src="{src}" alt="Key visual">'
    key = f'<figure class="keyvisual">{media}<figcaption>{L1}</figcaption></figure>'
    page.write_text(f"""<!DOCTYPE html>
{MARK}
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{product} · {names}</title>
<link rel="stylesheet" href="../../assets/site.css">
</head>
<body>
<div class="top"><div class="wrap"><a href="../../index.html">← All projects</a><span>{data["course"]} · {data["term"]}</span><img src="../../assets/school-logo.png" alt="School of Design, University of Haifa" width="500" height="92"></div></div>
<header class="hero"><div class="wrap">
  <div class="kicker">A new feature for {product}</div>
  <h1>Feature name</h1>
  <p class="lede">{L1}</p>
</div>
<div class="wrap">{key}<div class="stageset">{screens}</div>
  <dl class="meta">
    <div><dt>Designed by</dt><dd>{names}</dd></div>
    <div><dt>For</dt><dd>Lorem ipsum</dd></div>
    <div><dt>Platform</dt><dd>Lorem ipsum</dd></div>
  </dl>
</div>
</header>
{BODY}<footer><div class="wrap"><a href="../../index.html">← All projects</a><span>{names}</span></div></footer>
<script src="../../assets/site.js"></script>
</body>
</html>
""", encoding="utf-8")

with zipfile.ZipFile(root / "student-kit.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.write(root / "student-kit/PROMPT.md", "student-kit/PROMPT.md")
    z.write(root / "student-kit/template.html", "student-kit/projects/your-project/index.html")
    for f in sorted((root / "assets").rglob("*")):
        if f.is_file() and f.name != "projects.js":
            z.write(f, "student-kit/" + f.relative_to(root).as_posix())
print(f'{len(data["projects"])} projects built')
