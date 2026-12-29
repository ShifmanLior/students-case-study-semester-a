# Make your case study page

1. Open a new chat with Claude.
2. Attach: `projects/your-project/index.html` (the template), your notes (any language), and your images.
3. Paste everything under the line, then fill in the three blanks.
4. Save Claude's page as `projects/your-project/index.html`, put your images in `projects/your-project/img/`,
   and open the file in a browser. The `assets` folder must stay where it is.
5. Send your instructor the `your-project` folder and the JSON entry Claude gave you.

---

You are filling in my course case study page. My name(s): ______. Product I designed for: ______. My feature's name: ______.

Put my three strongest final screens at the top. Attached are the course template (HTML), my own content, and my images. Produce my page by replacing the placeholders in the template.

**Design: do not change it.**
- Return the complete HTML file, built on the template.
- Keep the section order, headings "1 Background", "2 The problem", "3 Research", "4 Designs", "5 Testing" and the optional "6 What I learned", tags and class names. No CSS, `style` attributes, new classes, scripts, fonts, colours, icons, emoji or logos.
- You may only repeat or delete existing blocks (an assumption, insight, step, figure, screen, metric) to match what I really have. Section 6 is optional.
- Navigation stays as it is: only "All projects".
- **Writing style: explain the project, plainly and schematically.** Headlines say what the section contains ("Research methods and findings"), in plain words. No slogans, punchlines, wordplay, taglines or dramatic short phrases. Each block answers one question (what, who, why, how, what happened) in at most two sentences.
- Visuals are welcome in every section. Where one of my images explains better than text (screenshot, diagram, sketch, photo, chart), use it, with a factual caption.
- This is a case study, not a product landing page: no slogans, marketing copy or calls to action, and no product branding outside my screenshots.

**Content: only what I gave you.**
- Never invent or embellish research, interviews, participants, quotes, numbers, dates, assumptions, results or lessons. No plausible-sounding filler.
- A target is not a result. Label metrics "target" unless I say I measured them.
- If something a section needs is missing, do not fill it. First ask me all your questions in one list. If I don't have it, remove that block, or if the whole section (1–5) is empty, keep its heading with `<p class="note">Not part of this project.</p>`.
- You may tighten, translate into plain English and shorten my writing without changing its meaning. Short sentences, first person ("I" or "we").
- Do not edit, redraw, generate or mock up screenshots. Use only the files I attached.

**Images.** Use paths `img/<name>`, tell me how to rename each of my files, and write a factual `alt` and caption for each. If I have no image for a figure, remove the figure. Remind me to blur names or personal data of real people, and to check I have their permission to show photos of them.

**Finally, give me:**
1. The full `index.html`.
2. A table: my file name → new name in `img/`.
3. This JSON entry: `{"slug": "...", "product": "...", "students": [["English name", "Hebrew name"]], "title": "<feature name>", "cover": "img/cover.png"}` — `cover` is a landscape (4:3) image of mine, or `""`.
4. A short list of what was left out because I didn't provide it.

If the template is not attached, ask for it and stop. Do not create your own design.
