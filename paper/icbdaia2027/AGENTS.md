# ICBDAIA 2027 manuscript workflow

- Keep all manuscript prose, equations, captions, and tables in `main.tex`. Do not split text into additional TeX files or external text inputs. Keep references in `references.bib`.
- After every manuscript, bibliography, or figure change, run `bash paper/icbdaia2027/build.sh` from the repository root and inspect the resulting PDF.
- Commit the rebuilt `paper/icbdaia2027/main.pdf` with its corresponding source changes. The PDF must remain in the same directory as `main.tex`; `build/` contains disposable intermediates.
- Preserve the official Springer class and bibliography style. Meet the 8–10-page limit by shortening content, not changing the template's margins, body font size, or line spacing.
- Follow the repository workflow: commit and push directly on `main`, using normal pushes and preserving history.
