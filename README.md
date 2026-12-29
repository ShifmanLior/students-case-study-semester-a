# Digital Product Design showcase

Static site, no dependencies. Open `index.html`, or serve the folder.

| Path | What it is |
|---|---|
| `index.html` | Home: project grid, sorted by product or by student |
| `projects/<slug>/` | One case study per project |
| `projects/guide/` | Page guide: what goes where |
| `assets/` | The one shared design (CSS, JS, fonts) |
| `data/projects.json` | Projects and students |
| `student-kit/` | Prompt and template; `student-kit.zip` is what you send students |

## Adding a student's page
1. Put their folder in `projects/<slug>/` (replacing the placeholder, if there is one), and set `"projectPages": true` in `data/projects.json` so the home cards link to the pages again.
2. In `data/projects.json` set that project's `title` and `cover`.
3. Run `python3 build.py`.

Without a `cover`, a placeholder drawing is used. Student names in English are transliterations: check them.
