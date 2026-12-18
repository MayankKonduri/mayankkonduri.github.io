# Editing notes

This is Mayank Konduri's personal website, a static site for GitHub Pages. See README.md for the file map.

- Change the source files (`content.py`, `build.py`, `styles.css`, `term.js`, `show.js`, `trace.svg`, `img/`), then run `python build.py`. Never hand-edit the generated files: `index.html`, `404.html`, `sitemap.xml` (only built when `SHOW_IN_SEARCH` is True), `robots.txt`, `.nojekyll` and `projects/*/index.html`.
- Commit the source files and the rebuilt pages together, since GitHub Pages serves the built HTML as it is.
- His phone number is on the résumé PDF by his choice: leave it there, and keep it out of the page text. Never add his personal Gmail address or home address. The only email on the pages is his UT address.
- Commit only as `MayankKonduri <94502502+MayankKonduri@users.noreply.github.com>`, with no other authors or co-author lines.
- The site is live on GitHub Pages, and every push to `main` updates it. Push only finished, checked changes.
- Keep every fact matched to his latest résumé. Do not add numbers or claims he has not given.
- After a change, check the pages at 390 px and 1280 px wide: no sideways scrolling, and the console at the top still types and answers `help`. Visitors who prefer reduced motion must see all text at once.
- `SHOW_IN_SEARCH` in `content.py` controls search listing. Leave it False unless the owner asks for the site to appear in search results.
