# Notes for coding assistants

This is Mayank Konduri's personal website, a static site for GitHub Pages. See README.md for the file map.

- Change the source files (`content.py`, `build.py`, `styles.css`, `term.js`, `show.js`, `trace.svg`, `img/`), then run `python build.py`. Never hand-edit the generated files: `index.html`, `404.html`, `sitemap.xml` (only built when `SHOW_IN_SEARCH` is True), `robots.txt`, `.nojekyll` and `projects/*/index.html`.
- Commit the source files and the rebuilt pages together, since GitHub Pages serves the built HTML as it is.
- Never add his phone number, his personal Gmail address or his home address. The only email on the site is his UT address.
- Commit as `MayankKonduri <94502502+MayankKonduri@users.noreply.github.com>`. Do not add AI co-author lines to commits.
- Do not make the repository public or turn on GitHub Pages unless he asks for it in plain words.
- Keep every fact matched to his latest résumé. Do not add numbers or claims he has not given.
- After a change, check the pages at 390 px and 1280 px wide: no sideways scrolling, and the console at the top still types and answers `help`. Visitors who prefer reduced motion must see all text at once.
- `SHOW_IN_SEARCH` in `content.py` controls search listing. Leave it False unless the owner asks for the site to appear in search results.
