# Digital Product Design showcase

Static site, no dependencies. Open `index.html`, or serve the folder.

| Path | What it is |
|---|---|
| `index.html` | Home: browse by product or student, index or grid, search |
| `projects/<slug>/` | One case study per project |
| `projects/diagnostic-robotics-triage/` | Sample, from the instructor's portfolio |
| `assets/` | The one shared design (CSS, JS, fonts) |
| `data/projects.json` | Projects and students |
| `student-kit/` | Prompt and template; `student-kit.zip` is what you send students |

## Adding a student's page
1. Put their folder in `projects/<slug>/` (replacing the placeholder).
2. In `data/projects.json` set that project's `title` and `cover`.
3. Run `python3 build.py`.

Without a `cover`, a placeholder drawing is used. Student names in English are transliterations: check them.
