# Course site: how to help a student team

This repository is the course site of Digital Product Design. Each team builds one project page.
The people you work with are design students, not developers. Most of them are new to GitHub.

## How to talk with them
- Answer in the language they write in (usually Hebrew). The page itself is in English.
- Use plain words. Run every git command for them, and say in one short sentence what it did (for example: "I saved your changes on your team's branch").
- Never ask them to type commands. If something needs them, tell them exactly what to click or answer.
- When they describe a change with a screenshot, use the screenshot.

## Your team's folder
- If you don't know the team yet, ask for the team's folder name. The folders are:
  fitpros, vmix, scout8, tabit-puklazova-shnap, uber, booking, tabit-shalom, wolt, monday.
- Work only inside `projects/<folder>/`.
- Don't change anything outside it: not `index.html`, `assets/`, `data/`, `build.py`, `README.md`, `CLAUDE.md`, `projects/guide/`, and not another team's folder. If something outside seems to need a change, stop and tell them to ask Lior.

## Branch
- At the start, get the latest `main` (pull), then create or switch to the branch `<folder>-page`.
- Never commit or push to `main`. Never force-push, and never delete a branch.

## Building the page
- Build `projects/<folder>/index.html` with the same structure and classes as `projects/guide/index.html`.
- Link the shared design the way the guide does: `../../assets/site.css` and `../../assets/site.js`. Don't add CSS, fonts, colours, logos or animations of your own. The product's branding appears only inside their screenshots and videos.
- Put all images and videos in `projects/<folder>/img/`. The visual at the top of the page is `img/hero` (mp4, gif, webp, png or jpg). The visual for the home page card is `img/cover`.
- Videos are muted and loop: `<video src="..." autoplay muted loop playsinline></video>`.
- Keep images under 1 MB and videos under 5 MB. If a file is bigger, tell them and offer to compress it.

## Content
- Use only the texts and images they give you. Plain English, short sentences, first person.
- The page explains their design process. It does not sell the product.
- Don't invent research, quotes, numbers or screens. If something is missing, ask them.

## Seeing the page
- After each change, open the page in their browser on their computer so they can see it right away, and ask what to fix.

## Saving and uploading
- When they ask to save, commit with a short, clear message.
- Push and open a Pull Request only when they say the page is final. Lior prefers one upload when the page is ready, not after every change.
- Pull Request title: `<Product> page: <team names>`. In the description, write the page title and one sentence about the project for the home page card.
- Tell them that Lior will review the Pull Request and may leave comments. When comments come, fix them on the same branch and push again; the same Pull Request updates.
- If git asks to sign in or something fails, explain it simply and suggest they ask Lior.
