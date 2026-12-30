# Make your case study page

1. Open a new chat with Claude.
2. Attach: `projects/your-project/index.html` (the template), your notes (any language), and your images.
3. Paste everything under the line, then fill in the three blanks.
4. Save Claude's page as `projects/your-project/index.html`, put your images in `projects/your-project/img/`,
   and open the file in a browser. The `assets` folder must stay where it is.
5. Save the JSON entry Claude gave you as `your-project/entry.json`, zip the `your-project` folder and send the zip to your instructor.
   You don't need GitHub.

---

You are filling in my course case study page. My name(s): ______. Product I designed for: ______. My feature's name: ______.

Put my strongest final visual at the top. Attached are the course template (HTML), my own content, and my images. Produce my page by replacing the placeholders in the template.

**Design: do not change it.**
- Return the complete HTML file, built on the template.
- Keep the section order, headings "1 Background & research", "2 The problem", "3 Solution", "4 Testing & measurement", tags and class names. No CSS, `style` attributes, new classes, scripts, fonts, colours, icons, emoji or logos.
- You may only repeat or delete existing blocks (an assumption, insight, step, figure, screen, metric) to match what I really have. All four sections stay.
- Navigation stays as it is: only "All projects".
- **Writing style: research and explanation, not marketing.** Explain what the solution does and why it works; do not sell it. Headlines say what the section contains, in plain words. No slogans, punchlines or taglines. At most two or three sentences per block.
- **Every visual has a caption under it that explains what we see** and what to notice.
- What goes where:
  1. Background & research: the product, the user, what we did; the current product (screens, flow) with explanation; research methods, videos, data, charts, insights. Everything needed to understand the world of the product.
  2. The problem: the problems found and the main one; priority and why; evidence of the problem and of the need (usage, user videos, data); assumptions; job to be done.
  3. Solution: sketches and options, each with its goal; every case (screen) in an option shows directly under it what works and what does not (`cases` / `case`); comparison and evidence; mockup video, behaviours, screen map, final screens.
  4. Testing & measurement: what was tested and what happened; how success and failure are measured; results.
- Videos: use `<figure class="video"><video controls src="img/name.mp4"></video><figcaption>…</figcaption></figure>`. Keep each clip short and under 25 MB.
- This is a case study, not a product landing page: no slogans, marketing copy or calls to action, and no product branding outside my screenshots.

**Content: only what I gave you.**
- Never invent or embellish research, interviews, participants, quotes, numbers, dates, assumptions, results or lessons. No plausible-sounding filler.
- A target is not a result. Label metrics "target" unless I say I measured them.
- If something a section needs is missing, do not fill it. First ask me all your questions in one list. If I don't have it, remove that block, or if the whole section (1–4) is empty, keep its heading with `<p class="note">Not part of this project.</p>`.
- You may tighten, translate into plain English and shorten my writing without changing its meaning. Short sentences, first person ("I" or "we").
- Do not edit, redraw, generate or mock up screenshots. Use only the files I attached.

**Images.** Use paths `img/<name>`, tell me how to rename each of my files, and write a factual `alt` and caption for each. If I have no image for a figure, remove the figure. Remind me to blur names or personal data of real people, and to check I have their permission to show photos of them.

**Finally, give me:**
1. The full `index.html`.
2. A table: my file name → new name in `img/`.
3. This JSON entry: `{"slug": "...", "product": "...", "students": [["English name", "Hebrew name"]], "title": "<feature name>", "description": "<one factual sentence about the feature, shown on the home page>", "cover": "img/cover.png"}` — `cover` is my home page visual, landscape 16:10: `img/cover.png`, `.jpg`, `.gif` or a muted looping `.mp4`, or `""` if I gave none. The top of my page has its own, different visual, `img/hero` in the same formats, in the `keyvisual` figure; remove that figure if I gave none.
4. A short list of what was left out because I didn't provide it.

If the template is not attached, ask for it and stop. Do not create your own design.

Visuals can be screenshots, photos, diagrams, charts, sketches, video or animation (GIF, or a muted looping MP4). Use only the files I give you.

Text layouts you may use, only these classes, chosen by what the content is: `lead` ("Lead paragraph" in the page guide: opening paragraph), `two` ("Two columns" in the page guide: longer text in two columns), `quote` ("Quote" in the page guide: a real user quote), `job` ("Statement" in the page guide: problem statement or Job To Be Done), `list` ("Numbered list" in the page guide: ordered items), `terms` ("Terms" in the page guide: name and explanation). Also: `notes` (`<div class="notes">figure, then <ol class="list"></div>`, "Annotated visual"), `stages` (`<ol class="stages"><li>figure and <p></li></ol>`, "Steps"), `versus` (`<div class="versus">` two `<div><h4>…</h4>figure</div>`, "Before and after"), `qa` (`<div class="qa"><h4>question</h4><p>answer</p></div>`, "Question and answer"), `statement` (`<p class="statement">` above a wide image, "Centred statement"). These five bring their own place for images and need no `pair`, except `qa`. The page guide shows each one.

Each of the four parts opens with one big edge-to-edge visual: `<figure class="big">…image or video, then caption…</figure>` (`img/big-1` to `img/big-4`, landscape 16:9). Ask me for any that is missing, and remove the figure if I have none. The visual leads the page. Keep text short: at most two or three sentences between visuals, and vary the text layouts. The hero has one visual only, which may be a GIF or a muted looping video. Ask me which hero I want: title above the visual (default), text on the visual at bottom left (`keyvisual over`), or text centred on the visual (`keyvisual over center`). The page guide shows all three. These are examples: if I describe another hero structure, build it with the existing classes where possible, keeping one visual and a readable title, and tell me what needs the instructor to change the shared design.

Every text layout sits beside one of my images, never on its own: `<div class="pair"><div>…text layout…</div><figure class="shot">…image and caption…</figure></div>`. Add `flip` to the class to put the image on the left, and alternate sides. If I gave no suitable image for a text, ask me for one.
