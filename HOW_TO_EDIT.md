# How to edit this website

Everything you write lives in the `content` folder. Edit those files in a plain-text editor (TextEdit set to plain text, or VS Code), then rebuild. Text pasted from Word, Google Docs, or a chat window can bring in curly quotes or extra spaces that break links.

| To change | Edit this file |
|---|---|
| Name, job title, email, profile links | `content/site.yml` |
| Home page: bio, education, honors | `content/about.md` |
| Publications (all pages that list papers) | `content/publications.yml` |
| Research page | `content/research.md` |
| Teaching page | `content/teaching.md` |
| Code page | `content/code.md` |

Do not edit the `.html` files. They are rebuilt from `content` and your changes would be overwritten.

## Rebuild and preview

On a Mac, double-click `build.command`. It rebuilds the site and opens it in your browser.
Or, in Terminal, from this folder:

    python3 build.py

If something is wrong (a missing PDF, a broken link), the script lists it under "Please check".

## Add a publication

Open `content/publications.yml`, copy an existing block, paste it where it belongs (newest first), and change the fields:

    - title: Title of the paper
      authors: C-T Chen, A Coauthor
      venue: Journal Name
      details: 12 (3), 456-470
      year: 2027
      badge: J. Name
      doi: 10.1234/abcd.5678
      pdf: 2027_jname.pdf
      selected: yes

- The first line of a block starts with `- `; the other lines start with two spaces.
- Leave out any line that does not apply.
- `pdf`: put the file in `assets/pdf` and write only its file name.
- `arxiv`: the number only, for example `2604.03276`.
- `code`: a web address.
- `note`: an award or article type, shown under the journal line.
- `link`: any other button, written as `Label | web address`. You can have several `link` lines.
- `selected: yes` also shows the paper on the home page.
- `summary`: one sentence shown under the paper on the home page only.
- Your own name is underlined automatically when written as `C-T Chen`.

## Writing the pages

The `.md` files use a few simple marks:

| You type | You get |
|---|---|
| `# title` | Page title |
| `> one sentence` | Grey introduction under the title |
| `## heading` | Section heading |
| A blank line | New paragraph |
| `**bold**` and `*italic*` | **bold** and *italic* |
| `[words](https://address)` | A link |
| `- item` | A bullet |
| `Papers: [A](address), [B](address)` (or `Paper:` for one) | Small grey line of paper links |
| `| 2016 | Main text | Smaller detail |` | A dated row, as in education and teaching |

In `about.md`, the line `{{selected_publications}}` marks where the selected papers appear.

## Add your photo

Save it as `assets/img/profile.jpg` and rebuild. It appears beside the bio.

## Editing online (after the site is on GitHub)

Open a file in the `content` folder on github.com, click the pencil icon, make your change, and click "Commit changes". The site rebuilds and updates in about a minute. If the build finds a problem, GitHub emails you and the live site stays as it was.

## Equations

Write equations in LaTeX. Use `$ ... $` inside a sentence and `$$ ... $$` as its own paragraph for a displayed equation:

    The bulk modulus $\kappa$ vanishes.

    $$
    \nabla \cdot \boldsymbol{\sigma} = \mathbf{0}
    $$

To put equations side by side, write them in one `$$ ... $$` block and separate them with a line that holds only `\qquad`. On a phone they stack instead. An equation that is still too wide for a phone shrinks to fit.

    $$
    \boldsymbol{\sigma} = \mathbb{C} : \boldsymbol{\varepsilon},
    \qquad
    \nabla \cdot \boldsymbol{\sigma} = \mathbf{0}
    $$

To break one long equation over two lines, use `\begin{aligned} ... \end{aligned}` with `\\` at the break, as in the loss equation in `research.md`. A `\\` outside `aligned` is not standard LaTeX.

To write an actual dollar sign, type `\$`. Equations need an internet connection to display, because the math fonts are loaded from the web.
