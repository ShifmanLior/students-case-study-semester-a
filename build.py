#!/usr/bin/env python3
"""Run after editing data/projects.json:  python3 build.py
Writes assets/projects.js, creates/refreshes placeholder pages (never touches a submitted page)
and rebuilds student-kit.zip."""
import html, json, pathlib, zipfile

root = pathlib.Path(__file__).parent
data = json.loads((root / "data/projects.json").read_text(encoding="utf-8"))
(root / "assets/projects.js").write_text(
    "window.SHOWCASE=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

MARK = "<!-- placeholder -->"
STAGES = ["Background &amp; research", "The problem", "Design", "Testing &amp; measurement"]
for n, p in enumerate(data["projects"]):
    page = root / "projects" / p["slug"] / "index.html"
    if page.exists() and MARK not in page.read_text(encoding="utf-8"):
        continue
    names = ", ".join(s[0] for s in p["students"])
    product = html.escape(p["product"])
    steps = "".join(f"<li>{i}. {s}</li>" for i, s in enumerate(STAGES, 1))
    page.parent.mkdir(parents=True, exist_ok=True)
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
  <div class="grid2">
    <div>
      <div class="kicker">A new feature for {product}</div>
      <h1>Case study in progress</h1>
      <p class="lede">By {names}. The full story will appear here once it is submitted.</p>
    </div>
    <div class="art" data-art="{p["device"]}" data-n="{n}"></div>
  </div>
  <ol class="steps" style="margin-top:48px">{steps}</ol>
</div></header>
<footer><div class="wrap"><a href="../../index.html">← All projects</a><span>{names}</span></div></footer>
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
