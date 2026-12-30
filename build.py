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
    # the home page visual; the project page has its own, img/hero.*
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
    return f'<figure><div class="slot {kind}"><b>{title}</b><span>{L1}</span></div><figcaption>{L1}</figcaption></figure>'


def phones(*titles):
    return '<div class="phones">' + "".join(slot(t, "phone") for t in titles) + "</div>"


def block(title, inner):
    return f"<div><h3>{title}</h3>{inner}</div>"


def option(title):
    """Each case is its own block: the visual, then directly under it what works and what does not."""
    pros = "".join(f"<div><h4>{t}</h4><ul><li>{L1}</li></ul></div>" for t in ("What works", "What does not"))
    case = f'<div class="case">{slot("Screen or wireframe", "phone")}<div class="pros">{pros}</div></div>'
    return (f'<div class="option"><div><h3>{title}</h3><p>{L1}</p></div>'
            f'<div class="cases">{case}{case}</div></div>')


def section(n, ident, name, *blocks):
    cls = ' class="dark"' if ident == "testing" else ""
    return (f'<section id="{ident}"{cls}><div class="wrap">\n'
            f'  <div class="head"><div class="stage"><b>{n}</b>{name}</div><h2>{H}</h2></div>\n'
            f'  <div class="body"><div class="col">\n' + "\n".join(blocks) + "\n  </div></div>\n</div></section>\n")


def pair(text, picture, flip=False):
    """A text layout beside an image; flip puts the image on the left."""
    return f'<div class="pair{" flip" if flip else ""}"><div>{text}</div>{slot(picture, "pic")}</div>'


S = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
lead = f'<p class="lead">{S}</p>'
two = f'<div class="two"><p>{L1}</p><p>{L1}</p></div>'
quote = f'<blockquote class="quote"><p>“{S}”</p><footer>Lorem ipsum, dolor</footer></blockquote>'
job = '<p class="job">When <b>lorem ipsum</b>, I want to <b>dolor sit amet</b>, so I can <b>consectetur</b>.</p>'


def items(*names):
    return '<ol class="list">' + "".join(f"<li>{n}</li>" for n in names) + "</ol>"


def terms(*names):
    return '<dl class="terms">' + "".join(f"<div><dt>{n}</dt><dd>{S}</dd></div>" for n in names) + "</dl>"

lead = pair(lead, "Image")
two = pair(f"<p>{L1}</p><p>{L1}</p>", "Image", True)
quote = pair(quote, "Photo of the user", True)
job = pair(job, "Image of the situation")


BODY = (
    section(1, "background", "Background &amp; research",
            lead,
            phones("Current screen", "Current screen", "Current screen"),
            pair(terms("The product", "The user", "What we did"), "Image", True),
            slot("Research video", "video-slot"),
            quote,
            slot("Data, charts or current flow"))
    + section(2, "problem", "The problem",
              job,
              slot("Evidence: photo, video or journey map"),
              block("Problems by priority", pair(items("Problem A (chosen)", "Problem B", "Problem C"), "Image of the problem")))
    + section(3, "design", "Solution",
              slot("Sketches"),
              option("Option A"),
              option("Option B"),
              slot("Prototype video or animation", "video-slot"),
              phones("Final screen", "Final screen", "Final screen"),
              pair(terms("Decision 1", "Decision 2"), "Detail of the design"))
    + section(4, "testing", "Testing &amp; measurement",
              lead,
              slot("Test video or before and after", "video-slot"),
              two,
              cols("Success measure", "Failure measure"))
)

for p in data["projects"]:
    page = root / "projects" / p["slug"] / "index.html"
    if page.exists() and MARK not in page.read_text(encoding="utf-8"):
        continue
    if not data.get("projectPages", True):
        # placeholders are removed while the switch is off; submitted pages are never touched
        page.unlink(missing_ok=True)
        if page.parent.exists() and not any(page.parent.iterdir()):
            page.parent.rmdir()
        continue
    names = ", ".join(s[0] for s in p["students"])
    product = html.escape(p["product"])
    page.parent.mkdir(parents=True, exist_ok=True)
    src = next((f"img/hero.{e}" for e in ("mp4", "webp", "gif", "png", "jpg", "svg")
                if (page.parent / f"img/hero.{e}").exists()), "")
    if not src:
        media = '<div class="slot video-slot"><b>Project visual: image, video or animation</b></div>'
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
<link rel="icon" type="image/svg+xml" href="../../assets/favicon.svg">
<link rel="stylesheet" href="../../assets/site.css">
</head>
<body>
<div class="top"><div class="wrap"><a href="../../index.html"><i class="tri" aria-hidden="true"></i>All projects</a><span class="course"><b>{data["course"]}</b><small>{data["term"]}</small></span><img src="../../assets/school-logo.png" alt="School of Design, University of Haifa" width="500" height="92"></div></div>
<header class="hero"><div class="wrap">
  <div class="kicker">A new feature for {product}</div>
  <h1>Feature name</h1>
  <p class="lede">{L1}</p>
</div>
<div class="wrap">{key}
  <dl class="meta">
    <div><dt>Designed by</dt><dd>{names}</dd></div>
    <div><dt>For</dt><dd>Lorem ipsum</dd></div>
  </dl>
</div>
</header>
{BODY}<footer><div class="wrap"><a href="../../index.html"><i class="tri" aria-hidden="true"></i>All projects</a><span>{names}</span></div></footer>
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
