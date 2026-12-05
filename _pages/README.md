# Teaching portfolio update — Role cards 2026

Target: `theophil-kroller/theophil-kroller.github.io`, `_pages/teaching.md`, section `Entrepreneurship: Pitch Feedback Role Cards`.

The existing June 2026 analysis is retained. The new comparison is inserted after the original survey setup and immediately before the historical preference plot. The update uses the same Jekyll `figure.liquid` includes and figure-note class as the original page. All new data are aggregate item votes; no new identifiable records or verbatim comments are uploaded. The December snapshot is explicitly preliminary. The new figures are available as PNG and SVG.

## Apply to your local repository (Python 3, no dependencies)

1. Extract this ZIP. Open a terminal in the extracted folder.
2. Check without writing: `python apply_update.py "C:/path/to/theophil-kroller.github.io" --check`
3. Apply: `python apply_update.py "C:/path/to/theophil-kroller.github.io"`
4. Review the diff, then in the repository run `git add _pages/teaching.md assets/img/role_cards_2026`, `git commit -m "Update role-card evaluation for winter 2026"`, and `git push origin main`.

## GitHub browser alternative

Upload all PNG and SVG files from `assets/` into `assets/img/role_cards_2026/`. Then edit `_pages/teaching.md` and insert the complete `teaching_update.md` immediately before this unique line:

```html
<p>The figure below shows a clear support with 15 out of 17 students preferring the role-card format over the usual unstructured feedback format.</p>
```

Commit the changes. No other portfolio sections need to be altered.

Open `preview.html` locally after extraction for a standalone preview (not an exact rendering of the Jekyll theme). The actual GitHub integration refused both creating a file and editing the existing file with HTTP 403; nothing was changed on GitHub. Site build and deployed appearance have not been verified. The insertion anchor was verified in the fetched original source.

`item_statistics.csv` and `preference.csv` contain supporting aggregate values. They are not copied by the installer. The item 1 text in the summer CSV is the exported, inadvertently amended wording, not the original historical wording; the original is preserved on the teaching page. The dot-box plot reconstructs exact marginal counts, not linked respondent records.
