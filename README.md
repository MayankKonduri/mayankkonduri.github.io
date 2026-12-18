# mayankkonduri.github.io

My personal website, live at https://mayankkonduri.github.io/.

It is a plain static site: HTML, CSS and a little JavaScript, with no framework. A short Python script writes the pages from one text file.

## Which file to change

| To change | Edit this file |
|---|---|
| Any words: intro, projects, jobs, awards, skills, papers, links | `content.py` |
| The highlights strip under the top section, and the page layout | `build.py` |
| Colors, fonts, sizes and spacing | `styles.css` |
| The console at the top: typing speed and commands such as `help` | `term.js` |
| The picture slideshow on project pages: speed and the clickable bar | `show.js` |
| Which pictures each slideshow shows, and in what order | `ORDER` and `MAINCAP` near the top of `build.py` |
| A different picture for a project's home page card | `CARD` near the top of `build.py` |
| Project order | the order of `PROJECTS` in `content.py` |
| The tools listed on each project card | `STACK` at the end of `content.py` |
| Which experience roles link to a project page | `JOBLINK` in `content.py` |
| A project picture that plays a video | put the .mp4 in `video/`, then add it to `VIDEO` near the top of `build.py` |
| The circuit lines behind the top section | `trace.svg` |
| Pictures | `img/` (then point to the new file in `content.py`) |
| Résumé | put the PDF in this folder as `Mayank-Konduri-Resume.pdf` (it is offline for now) |
| Turn the Résumé button off (it shows a pop-up message instead) or back on | `RESUME_ON` and `RESUME_NOTE` at the top of `content.py` |
| Papers linked from project pages | `docs/` (then add a button in that project's list in `content.py`) |

Do not edit `index.html`, `404.html`, `sitemap.xml` or the files in `projects/` by hand. `build.py` writes them, so it would overwrite your changes.

## Rebuild after a change

You need Python 3.

```bash
pip install pillow
python build.py
```

It prints `built 10 pages`.

## Look at it on your computer

Run this in this folder, then open http://localhost:8000 in your browser.

```bash
python -m http.server 8000
```

Opening `index.html` directly works for the home page, but the project links need the command above.

## Put it online

The site is live at https://mayankkonduri.github.io/ and every push to `main` updates it within a minute or two.

It is hidden from search: anyone with the link can open it, but every page asks Google and other search engines not to list it. To let it show up when people search your name, set `SHOW_IN_SEARCH = True` at the top of `content.py`, run `python build.py`, and push. Then add the site in Google Search Console so Google finds it sooner.

## Good to know

- `img/og.png` is the picture shown when someone shares the link on LinkedIn or in a message. If you change the top of the home page, replace it with a new 1200 by 630 screenshot of the top section, fully typed.
- Your phone number is only on the résumé PDF. Keep it and your personal email out of the page text.
- Colors: burnt orange `#bf5700`, black `#111`, white. Fonts: Space Mono for headings and the console, Space Grotesk for paragraphs.
